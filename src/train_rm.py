"""
Train a Bradley-Terry reward model (Qwen + LoRA) on parallel English-Arabic pairs.

python -m src.train_rm experiments/02_train_reward_bradley_consistency_lambda_0.1/config.yaml

One loss covers B0 / B2 / B3: 
    w_en * BT_en + w_ar * BT_ar + lam * mean((m_en - m_ar)^2)
"""

import sys
import math
import yaml
import random
import shutil
from pathlib import Path
from loguru import logger

import torch
import torch.nn.functional as F
from peft import LoraConfig, get_peft_model
from torch.utils.data import ConcatDataset, DataLoader, Subset
from transformers import AutoModelForSequenceClassification, AutoTokenizer, get_cosine_schedule_with_warmup

from src.datasets import CulturalAlignmentDataset, UltraFeedbackArabicDataset

TRAIN_DATASETS = {cls.NAME: cls for cls in (UltraFeedbackArabicDataset, CulturalAlignmentDataset)}


def build_model(cfg: dict):
    m = cfg["model"]
    tok = AutoTokenizer.from_pretrained(m["path"])
    tok.padding_side = "right"  # the scalar head reads the last non-pad token
    if tok.pad_token is None:
        tok.pad_token = tok.eos_token

    model = AutoModelForSequenceClassification.from_pretrained(m["path"], num_labels=1, torch_dtype=getattr(torch, m.get("dtype", "bfloat16")))
    model.config.pad_token_id = tok.pad_token_id
    if m.get("gradient_checkpointing", False):
        model.gradient_checkpointing_enable(gradient_checkpointing_kwargs={"use_reentrant": False})
    lora = m["lora"]
    model = get_peft_model(model, LoraConfig(  # task_type SEQ_CLS keeps the "score" head trainable (modules_to_save)
        task_type="SEQ_CLS", r=lora["r"], lora_alpha=lora["alpha"], lora_dropout=lora["dropout"],
        target_modules=lora["target_modules"]))
    model.print_trainable_parameters()
    return model, tok


def encode(tok, prompt: list, response: str, max_len: int) -> list[int]:
    """Chat template of prompt + assistant response. Left-truncate so the response end is kept."""
    text = tok.apply_chat_template(prompt + [{"role": "assistant", "content": response}], tokenize=False)
    return tok(text, add_special_tokens=False)["input_ids"][-max_len:]


def make_collate(tok, max_len: int):
    def collate(records: list[dict]) -> dict:
        batch = {}
        for lang in ("en", "ar"):  # [chosen_0..chosen_B-1, rejected_0..rejected_B-1] -> [2B, T]
            ids = [encode(tok, r[lang]["prompt"], r[lang][k], max_len) for k in ("chosen", "rejected") for r in records]
            batch[lang] = tok.pad({"input_ids": ids}, return_tensors="pt")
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


def reward_loss(model, batch, w_en, w_ar, lam, clamp_min, clamp_max, detach_en):
    langs = ["en"] if (w_ar == 0 and lam == 0) else ["en", "ar"]  # B0: skip the Arabic forward pass
    m = margins(model, batch, langs)
    loss = w_en * -F.logsigmoid(m["en"]).mean()
    logs = {"bt_en": -F.logsigmoid(m["en"]).mean().item(), "acc_en": (m["en"] > 0).float().mean().item()}
    if "ar" in m:
        bt_ar = -F.logsigmoid(m["ar"]).mean()
        m_en = m["en"].clamp(clamp_min, clamp_max)  # clamp only inside the consistency term
        m_ar = m["ar"].clamp(clamp_min, clamp_max)
        if detach_en:  # ablation: English margin is a fixed target
            m_en = m_en.detach()
        cons = ((m_en - m_ar) ** 2).mean()
        loss = loss + w_ar * bt_ar + lam * cons
        logs |= {"bt_ar": bt_ar.item(), "cons": cons.item(), "acc_ar": (m["ar"] > 0).float().mean().item(),
                 "flip": ((m["en"] > 0) != (m["ar"] > 0)).float().mean().item()}
    return loss, logs


@torch.no_grad()
def evaluate(model, loader) -> dict:
    model.eval()
    en, ar = [], []
    for batch in loader:
        m = margins(model, batch, ["en", "ar"])
        en.append(m["en"].cpu())
        ar.append(m["ar"].cpu())
    model.train()
    en, ar = torch.cat(en), torch.cat(ar)
    return {"acc_en": (en > 0).float().mean().item(), "acc_ar": (ar > 0).float().mean().item(),
            "flip": ((en > 0) != (ar > 0)).float().mean().item()}


def load_split(cfg: dict, names: list[str], split: str, max_samples: int | None):
    ds = ConcatDataset([TRAIN_DATASETS[n](cfg["data"]["root"], split, mode="parallel") for n in names])
    if max_samples and max_samples < len(ds):
        ds = Subset(ds, random.Random(cfg["seed"]).sample(range(len(ds)), max_samples))
    return ds


def main(config_path: str) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    random.seed(cfg["seed"])
    torch.manual_seed(cfg["seed"])
    d, t = cfg["data"], cfg["train"]
    out = Path(t["output_dir"])
    out.mkdir(parents=True, exist_ok=True)
    logger.add(out / "train.log")

    model, tok = build_model(cfg)
    model.to("cuda" if torch.cuda.is_available() else "cpu")
    collate = make_collate(tok, d["max_len"])
    train = load_split(cfg, d["train"], "train", d.get("max_train_samples"))
    val = load_split(cfg, d["val"], "validation", d.get("max_val_samples"))
    logger.info(f"train pairs {len(train)}, val pairs {len(val)}")
    loader = DataLoader(train, t["batch_size"], shuffle=True, collate_fn=collate, num_workers=t.get("num_workers", 2))
    val_loader = DataLoader(val, t.get("eval_batch_size", t["batch_size"]), collate_fn=collate)

    total = t["epochs"] * (len(loader) // t["grad_accum"])
    if t.get("max_steps"):
        total = min(total, t["max_steps"]) if total else t["max_steps"]
    params = [p for p in model.parameters() if p.requires_grad]
    opt = torch.optim.AdamW(params, lr=t["lr"], weight_decay=t.get("weight_decay", 0.0))
    sched = get_cosine_schedule_with_warmup(opt, math.ceil(t["warmup_ratio"] * total), total)

    step, best, running = 0, -1.0, {}
    model.train()
    for epoch in range(t["epochs"]):
        for i, batch in enumerate(loader):
            loss, logs = reward_loss(model, batch, **cfg["loss"])
            (loss / t["grad_accum"]).backward()
            for k, v in logs | {"loss": loss.item()}.items():
                running[k] = running.get(k, 0.0) + v / t["grad_accum"]
            if (i + 1) % t["grad_accum"]:
                continue
            torch.nn.utils.clip_grad_norm_(params, t.get("max_grad_norm", 1.0))
            opt.step()
            sched.step()
            opt.zero_grad(set_to_none=True)
            step += 1
            if step % t.get("log_every", 10) == 0 or step == 1:
                mem = torch.cuda.max_memory_allocated() / 2**30 if torch.cuda.is_available() else 0
                logger.info(f"step {step}/{total} lr {sched.get_last_lr()[0]:.2e} mem {mem:.2f}GB "
                            + " ".join(f"{k} {v:.4f}" for k, v in running.items()))
            running = {}
            if step % t["eval_every"] == 0 or step == total:
                metrics = evaluate(model, val_loader)
                score = (metrics["acc_en"] + metrics["acc_ar"]) / 2
                logger.info(f"eval step {step}: " + " ".join(f"{k} {v:.4f}" for k, v in metrics.items()))
                if score > best:
                    best = score
                    model.save_pretrained(out / "best")
                    logger.info(f"saved best (mean acc {best:.4f}) to {out / 'best'}")
            if step >= total:
                break
        if step >= total:
            break

    model.save_pretrained(out / "final")
    tok.save_pretrained(out / "final")
    shutil.copy(config_path, out / "config.yaml")
    logger.info(f"done, best mean acc {best:.4f}, saved to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
