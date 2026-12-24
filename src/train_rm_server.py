# Length balancing and selective correction by OpenAI GPT-6. User prompt: "how to run two expirments ?"
# Split into separate opt-in functions with tqdm by Claude Opus 5.5 (claude-opus-5-5). User prompt: "1. add tqdm for
# all loops, 2. make it modular add new functions instead of updating it like that 3. the old expirments should
# reproducable so config should access none params of new params and when run it like the modifcaitons wont run"
# Copied from src/train_rm.py by Claude Opus 5.5 (claude-opus-5-5) with wandb swapped for local mlflow. User prompt:
# "copy train_rm to train_rm_server.py that use local mlflow instead of wandb"
# H200 version (T4 fp16/GradScaler/sdpa patch removed; bf16, TF32, attn_implementation, fused AdamW added) by Claude
# Opus 5.5. User prompt: "I am using H200 so we can remove optimizations of T4 and add optimizations of H200"
# tqdm on eval and pair-length loops by Claude Opus 5.5. User prompt: "sorry I meant tqdm* for all loops"
# Hub checkpoint upload removed by Claude Opus 5.5. User prompt: "remove writing checkpoint to hf from train_rm_server"
# Inherited from train_rm.py: train.group_by_length (HF-style) and fp32 trainable params by Claude Opus 5.5. User prompt: "Can we turn off
# grad checkpoint and increase batch size ..." ... "Okay let's do plan"
"""
Train a Bradley-Terry reward model (Qwen + LoRA) on parallel English-Arabic pairs.

python -m src.train_rm_server experiments/02_train_reward_bradley_consistency_lambda_0.1/config_h200.yaml
mlflow ui   # browse runs (same folder, or set mlflow_tracking_uri / MLFLOW_TRACKING_URI)

One loss covers B0 / B2 / B3:
    w_en * BT_en + w_ar * BT_ar + lam * mean((m_en - m_ar)^2)
Opt-in (absent / null / false = old behavior, so old configs reproduce exactly):
    loss.length_balance: {similar_ratio, max_weight}  weights BT by length group per source and language
    loss.correction: true                             replaces margin matching with selective flip repair
"""

import sys
import json
import math
import yaml
import random
import shutil
from bisect import bisect_right
from collections import Counter, defaultdict
from pathlib import Path
from loguru import logger

import torch
import mlflow
import torch.nn.functional as F
from peft import LoraConfig, PeftModel, get_peft_model
from torch.utils.data import ConcatDataset, DataLoader, Subset
from tqdm.auto import tqdm
from transformers import AutoModelForSequenceClassification, AutoTokenizer, get_cosine_schedule_with_warmup

from src.datasets import CulturalAlignmentDataset, UltraFeedbackArabicDataset

torch.backends.cuda.matmul.allow_tf32 = True  # fp32 matmuls (score head, LoRA in fp32) on Hopper tensor cores
torch.backends.cudnn.allow_tf32 = True

TRAIN_DATASETS = {cls.NAME: cls for cls in (UltraFeedbackArabicDataset, CulturalAlignmentDataset)}


def build_model(cfg: dict, resume: Path | None = None):
    m = cfg["model"]
    tok = AutoTokenizer.from_pretrained(m["path"])
    model = AutoModelForSequenceClassification.from_pretrained(  # attn_implementation: sdpa or flash_attention_2
        m["path"], num_labels=1, torch_dtype=getattr(torch, m["dtype"]),
        attn_implementation=m.get("attn_implementation", "sdpa"))
    model.config.pad_token_id = tok.pad_token_id  # Qwen3 config.json has none; the head needs it to find the last token
    if m["gradient_checkpointing"]:
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    if resume:  # adapter + score head from a checkpoint
        model = PeftModel.from_pretrained(model, str(resume), is_trainable=True)
    else:
        lora = m["lora"]
        model = get_peft_model(model, LoraConfig(  # task_type SEQ_CLS keeps the "score" head trainable (modules_to_save)
            task_type="SEQ_CLS", r=lora["r"], lora_alpha=lora["alpha"], lora_dropout=lora["dropout"],
            target_modules=lora["target_modules"]))
    for p in model.parameters():  # LoRA + score head train in fp32 on the bf16 base (bf16 autocast in the forward)
        if p.requires_grad:
            p.data = p.data.float()
    model.print_trainable_parameters()
    return model, tok


def encode(tok, prompt: list, response: str, max_len: int) -> list[int]:
    """Chat template of prompt + assistant response. Left-truncate so the response end is kept."""
    text = tok.apply_chat_template(prompt + [{"role": "assistant", "content": response}], tokenize=False)
    return tok(text, add_special_tokens=False)["input_ids"][-max_len:]


def length_group(pair: dict, similar_ratio: float) -> str:
    """short / similar / long by the chosen-to-rejected character-length ratio."""
    ratio = (1 + len(pair["chosen"])) / (1 + len(pair["rejected"]))
    return "short" if ratio < 1 / similar_ratio else "long" if ratio > similar_ratio else "similar"


def group_weights(counts: Counter, max_weight: float) -> dict:
    """Equal total weight per group, capped at max_weight; the excess of capped rare groups goes to the others."""
    remaining, weights = sum(counts.values()), {}
    for group in sorted(counts, key=counts.get):
        weights[group] = min(max_weight, remaining / (len(counts) - len(weights)) / counts[group])
        remaining -= counts[group] * weights[group]
    return weights


def add_length_weights(ds, similar_ratio: float, max_weight: float) -> None:
    """Store record["bt_weights"][lang] on the train pairs, balanced separately per source and language."""
    if similar_ratio < 1 or max_weight < 1:
        raise ValueError("similar_ratio and max_weight must be at least 1")
    concat, indices = (ds.dataset, ds.indices) if isinstance(ds, Subset) else (ds, range(len(ds)))
    for lang in ("en", "ar"):
        groups = defaultdict(list)
        for i in tqdm(indices, desc=f"length groups {lang}"):
            groups[bisect_right(concat.cumulative_sizes, i)].append((i, length_group(concat[i][lang], similar_ratio)))
        for pairs in groups.values():
            weights = group_weights(Counter(g for _, g in pairs), max_weight)
            for i, g in tqdm(pairs, desc=f"length weights {lang}", leave=False):
                concat[i].setdefault("bt_weights", {})[lang] = weights[g]


def make_collate(tok, max_len: int):
    def collate(records: list[dict]) -> dict:
        batch = {}
        for lang in ("en", "ar"):  # [chosen_0..chosen_B-1, rejected_0..rejected_B-1] -> [2B, T]
            ids = [encode(tok, r[lang]["prompt"], r[lang][k], max_len) for k in ("chosen", "rejected") for r in records]
            batch[lang] = tok.pad({"input_ids": ids}, return_tensors="pt")
        return batch
    return collate


def make_weighted_collate(tok, max_len: int):
    """make_collate plus batch["{lang}_weight"] from record["bt_weights"] (length_balance only)."""
    base = make_collate(tok, max_len)
    def collate(records: list[dict]) -> dict:
        batch = base(records)
        for lang in ("en", "ar"):
            batch[lang + "_weight"] = torch.tensor([r["bt_weights"][lang] for r in records], dtype=torch.float32)
        return batch
    return collate


def margins(model, batch: dict, langs: list[str]) -> dict:
    out = {}
    for lang in langs:
        enc = {k: v.to(model.device) for k, v in batch[lang].items()}
        r = model(**enc).logits.squeeze(-1).float()  # [2B]
        r_c, r_r = r.chunk(2)
        out[lang] = r_c - r_r
    return out


def bt_loss(m: torch.Tensor, weight: torch.Tensor | None = None) -> torch.Tensor:
    """Bradley-Terry loss, optionally per-pair weighted (length_balance)."""
    values = -F.logsigmoid(m)
    return (values * weight.to(values.device)).mean() if weight is not None else values.mean()


def margin_matching(m: dict, clamp_min: float, clamp_max: float, detach_en: bool) -> torch.Tensor:
    m_en = m["en"].clamp(clamp_min, clamp_max)  # clamp only inside the consistency term
    m_ar = m["ar"].clamp(clamp_min, clamp_max)
    if detach_en:  # ablation: English margin is a fixed target
        m_en = m_en.detach()
    return ((m_en - m_ar) ** 2).mean()


def selective_correction(m: dict) -> torch.Tensor:
    """On an EN/AR flip, push up only the nonpositive margin."""
    flip = (m["en"] > 0) != (m["ar"] > 0)
    wrong = torch.where(m["en"] > 0, m["ar"], m["en"])
    return (flip * torch.sigmoid(-wrong)).mean()


def reward_loss(model, batch, w_en, w_ar, lam, clamp_min=-10.0, clamp_max=10.0, detach_en=False,
                correction=False, length_balance=None):
    langs = ["en"] if (w_ar == 0 and lam == 0) else ["en", "ar"]  # B0: skip the Arabic forward pass
    m = margins(model, batch, langs)
    bt = {lang: bt_loss(m[lang], batch[lang + "_weight"] if length_balance else None) for lang in langs}
    loss = w_en * bt["en"]
    logs = {"bt_en": bt["en"].item(), "acc_en": (m["en"] > 0).float().mean().item()}
    if "ar" in m:
        cons = selective_correction(m) if correction else margin_matching(m, clamp_min, clamp_max, detach_en)
        loss = loss + w_ar * bt["ar"] + lam * cons
        logs |= {"bt_ar": bt["ar"].item(), "cons": cons.item(), "acc_ar": (m["ar"] > 0).float().mean().item(),
                 "flip": ((m["en"] > 0) != (m["ar"] > 0)).float().mean().item()}
    return loss, logs


@torch.no_grad()
def evaluate(model, loader) -> dict:
    model.eval()
    en, ar = [], []
    for batch in tqdm(loader, desc="eval", leave=False):
        m = margins(model, batch, ["en", "ar"])
        en.append(m["en"].cpu())
        ar.append(m["ar"].cpu())
    model.train()
    en, ar = torch.cat(en), torch.cat(ar)
    return {"acc_en": (en > 0).float().mean().item(), "acc_ar": (ar > 0).float().mean().item(),
            "flip": ((en > 0) != (ar > 0)).float().mean().item()}


def compute_pair_lengths(tok, ds, langs: list[str]) -> list[int]:
    """Tokens of each pair's longer side (prompt + response, no chat template) in its longest used language."""
    records = [ds[i] for i in tqdm(range(len(ds)), desc="pair lengths")]
    lengths = [0] * len(records)
    for lang in langs:
        for key in ("chosen", "rejected"):
            texts = [" ".join(m["content"] for m in r[lang]["prompt"]) + r[lang][key] for r in records]
            for i, ids in enumerate(tok(texts, add_special_tokens=False)["input_ids"]):
                lengths[i] = max(lengths[i], len(ids))
    return lengths


def group_by_length(order: list[int], lengths: list[int], step_size: int, n_steps: int, seed: int) -> list[int]:
    """HF-style: sort each run of n_steps * step_size shuffled pairs by length, cut it into optimizer steps and
    shuffle the steps. Micro-batches hold similar lengths (less padding) and there is no short-to-long trend."""
    rng, out = random.Random(seed), []
    for start in tqdm(range(0, len(order), step_size * n_steps), desc="group by length", leave=False):
        chunk = sorted(order[start:start + step_size * n_steps], key=lengths.__getitem__)
        steps = [chunk[i:i + step_size] for i in range(0, len(chunk), step_size)]
        rng.shuffle(steps)
        out += [i for st in steps for i in st]
    return out


def load_split(cfg: dict, names: list[str], split: str, max_samples: int | None):
    parts = []
    for name in names:
        parts.append(TRAIN_DATASETS[name](cfg["data"]["root"], split, mode="parallel"))
    ds = ConcatDataset(parts)
    if max_samples and max_samples < len(ds):
        ds = Subset(ds, random.Random(cfg["seed"]).sample(range(len(ds)), max_samples))
    return ds


def save_checkpoint(model, opt, sched, step: int, best: float, out: Path, keep: int) -> None:
    """HF-format checkpoint of the LoRA adapter + score head only, plus optimizer state to resume."""
    path = out / f"checkpoint-{step}"
    model.save_pretrained(str(path))
    torch.save({"step": step, "best": best, "opt": opt.state_dict(), "sched": sched.state_dict()},
               path / "trainer_state.pt")
    for old in sorted(out.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))[:-keep]:
        shutil.rmtree(old)
    logger.info(f"saved checkpoint {path}")


def find_resume(out: Path, resume_from: str | None) -> Path | None:
    """resume_from: null, a checkpoint folder, or "latest" (newest checkpoint-* in output_dir)."""
    if resume_from != "latest":
        return Path(resume_from) if resume_from else None
    ckpts = sorted(out.glob("checkpoint-*"), key=lambda p: int(p.name.split("-")[1]))
    return ckpts[-1] if ckpts else None


def flatten(d: dict, prefix: str = "") -> dict:
    """Nested config -> {"train.lr": ...} for mlflow.log_params (values cut to mlflow's 6000-char limit)."""
    out = {}
    for k, v in d.items():
        if isinstance(v, dict):
            out |= flatten(v, f"{prefix}{k}.")
        else:
            out[f"{prefix}{k}"] = str(v)[:6000]
    return out


def main(config_path: str) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    random.seed(cfg["seed"])
    torch.manual_seed(cfg["seed"])
    d, t = cfg["data"], cfg["train"]
    out = Path(t["output_dir"])
    out.mkdir(parents=True, exist_ok=True)
    logger.remove()
    logger.add(lambda msg: tqdm.write(msg, end=""), colorize=True)  # log lines don't break the progress bar
    logger.add(out / "train.log")

    resume = find_resume(out, t.get("resume_from"))
    # mlflow_experiment (falls back to wandb_project, null disables); local store unless mlflow_tracking_uri is set
    experiment = cfg.get("mlflow_experiment", cfg.get("wandb_project"))
    use_mlflow = bool(experiment)
    if use_mlflow:  # run id saved in output_dir, so a resumed run continues the same mlflow run
        if cfg.get("mlflow_tracking_uri"):
            mlflow.set_tracking_uri(cfg["mlflow_tracking_uri"])
        mlflow.set_experiment(experiment)
        id_file = out / "mlflow_run_id"
        if id_file.exists():
            mlflow.start_run(run_id=id_file.read_text())
        else:
            id_file.write_text(mlflow.start_run(run_name=cfg["run_name"]).info.run_id)
            mlflow.log_params(flatten(cfg))
    model, tok = build_model(cfg, resume)
    model.to("cuda" if torch.cuda.is_available() else "cpu")
    collate = make_collate(tok, d["max_len"])
    train = load_split(cfg, d["train"], "train", d.get("max_train_samples"))
    val = load_split(cfg, d["val"], "validation", d.get("max_val_samples"))
    train_collate = collate
    if cfg["loss"].get("length_balance"):
        add_length_weights(train, **cfg["loss"]["length_balance"])
        train_collate = make_weighted_collate(tok, d["max_len"])
    logger.info(f"train pairs {len(train)}, val pairs {len(val)}")
    val_loader = DataLoader(val, t.get("eval_batch_size", t["batch_size"]), collate_fn=collate, pin_memory=True)

    bs, ga = t["batch_size"], t["grad_accum"]
    steps_per_epoch = len(train) // (bs * ga)
    total = min(t["epochs"] * steps_per_epoch, t.get("max_steps") or math.inf)
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=t["lr"], weight_decay=t.get("weight_decay", 0.0),
                            fused=torch.cuda.is_available())
    sched = get_cosine_schedule_with_warmup(opt, math.ceil(t["warmup_ratio"] * total), total)
    # train.amp: null (run in model.dtype) or bfloat16 autocast (no GradScaler needed)
    amp = getattr(torch, t["amp"]) if t.get("amp") else None
    autocast = lambda: torch.autocast("cuda", dtype=amp, enabled=amp is not None)

    step, best = 0, -1.0
    if resume:
        state = torch.load(resume / "trainer_state.pt", weights_only=False)
        opt.load_state_dict(state["opt"])
        sched.load_state_dict(state["sched"])
        step, best = state["step"], state["best"]
        logger.info(f"resumed from {resume} at step {step}")

    # group_by_length: n optimizer steps per length-sorted group (null disables); pointless at batch_size 1
    langs = ["en"] if (cfg["loss"]["w_ar"] == 0 and cfg["loss"]["lam"] == 0) else ["en", "ar"]
    lengths = None
    if t.get("group_by_length") and bs > 1:  # cached in output_dir: computing takes a few minutes
        cache = out / "pair_lengths.json"
        lengths = json.loads(cache.read_text()) if cache.exists() else compute_pair_lengths(tok, train, langs)
        cache.write_text(json.dumps(lengths))

    running, n_logged = {}, 0
    pbar = tqdm(total=total, initial=step, desc=cfg["run_name"])
    model.train()
    for epoch in range(step // steps_per_epoch, t["epochs"]):
        # fixed order per epoch, so a resumed run skips exactly the pairs already seen
        order = torch.randperm(len(train), generator=torch.Generator().manual_seed(cfg["seed"] + epoch)).tolist()
        order = order[:steps_per_epoch * bs * ga]
        if lengths:
            order = group_by_length(order, lengths, bs * ga, t["group_by_length"], cfg["seed"] + epoch)
        order = order[(step % steps_per_epoch) * bs * ga:]
        loader = DataLoader(Subset(train, order), bs, collate_fn=train_collate, num_workers=t.get("num_workers", 2),
                            pin_memory=True)
        for i, batch in enumerate(loader):
            with autocast():
                loss, logs = reward_loss(model, batch, **cfg["loss"])
            (loss / ga).backward()
            for k, v in (logs | {"loss": loss.item()}).items():
                running[k] = running.get(k, 0.0) + v / ga
            if (i + 1) % ga:
                continue
            torch.nn.utils.clip_grad_norm_(params, t.get("max_grad_norm", 1.0))
            opt.step()
            sched.step()
            opt.zero_grad(set_to_none=True)
            step += 1
            n_logged += 1
            pbar.update()
            if step % t.get("log_every", 10) == 0 or step == 1:  # averages over the steps since the last log
                avg = {k: v / n_logged for k, v in running.items()}
                pbar.set_postfix(loss=f"{avg['loss']:.4f}")
                mem = torch.cuda.max_memory_allocated() / 2**30 if torch.cuda.is_available() else 0
                logger.info(f"step {step}/{total} lr {sched.get_last_lr()[0]:.2e} mem {mem:.2f}GB "
                            + " ".join(f"{k} {v:.4f}" for k, v in avg.items()))
                if use_mlflow:
                    mlflow.log_metrics({f"train/{k}": v for k, v in avg.items()} | {"train/lr": sched.get_last_lr()[0]},
                                       step=step)
                running, n_logged = {}, 0
            if step % t["eval_every"] == 0 or step == total:
                with autocast():
                    metrics = evaluate(model, val_loader)
                score = (metrics["acc_en"] + metrics["acc_ar"]) / 2
                logger.info(f"eval step {step}: " + " ".join(f"{k} {v:.4f}" for k, v in metrics.items()))
                if use_mlflow:
                    mlflow.log_metrics({f"val/{k}": v for k, v in metrics.items()} | {"val/mean_acc": score}, step=step)
                if score > best:
                    best = score
                    model.save_pretrained(str(out / "best"))
                    logger.info(f"saved best (mean acc {best:.4f}) to {out / 'best'}")
            if step % t["save_every"] == 0 or step == total:
                save_checkpoint(model, opt, sched, step, best, out, t.get("save_total_limit", 2))
            if step >= total:
                break
        if step >= total:
            break
    pbar.close()

    model.save_pretrained(str(out / "final"))
    tok.save_pretrained(out / "final")
    shutil.copy(config_path, out / "config.yaml")
    shutil.copy(config_path, out / "final" / "config.yaml")
    logger.info(f"done, best mean acc {best:.4f}, saved to {out}")
    if use_mlflow:
        mlflow.end_run()


if __name__ == "__main__":
    main(sys.argv[1])
