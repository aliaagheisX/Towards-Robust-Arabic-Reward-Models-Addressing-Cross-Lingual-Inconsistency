# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "how to run eval it write command here in terminal dont run it
# but add consistency check first in evaluation". Metrics from docs/aligned_plan.md (Order of work, step 1) and
# docs/training_pseudocode.md section 5. metrics() and bootstrap() moved to src/metrics.py for src/plots/plot.py.
# Stale-cache check added for "drop M-RewardBench samples from dataset and by hand now from scores".
# Missing-checkpoint error added after a traceback: a missing local folder was being looked up as a hub id.
"""
Score trained checkpoints and off-the-shelf reward models on parallel EN-AR sets, then report consistency and accuracy.

python -m src.evaluate experiments/eval/config.yaml

Per model and dataset (parallel pairs only, both languages present):
  consistency: flip, spearman (EN vs AR scores of the same response), z-scored AR-EN gap, mean |margin| per language,
               and the agreement table (both right / both wrong / only EN right / only AR right)
  accuracy:    acc_en, acc_ar
95% paired-bootstrap intervals for every metric, and for the differences listed under `compare`.
Scores are cached in output_dir/scores, so re-runs only score new models.
"""

import sys
import json
from pathlib import Path

import numpy as np
import torch
import yaml
from loguru import logger
from peft import PeftModel
from torch.utils.data import ConcatDataset
from tqdm.auto import tqdm
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from src.datasets import ArabPrefDataset, MRewardBenchDataset
from src.metrics import bootstrap
from src.train_rm_server import TRAIN_DATASETS, encode, load_split

DATASETS = TRAIN_DATASETS | {cls.NAME: cls for cls in (ArabPrefDataset, MRewardBenchDataset)}


def load_model(path: str, dtype):
    """A LoRA checkpoint folder from train_rm_server (adapter + score head), or an HF reward model id."""
    adapter = Path(path) / "adapter_config.json"
    if not Path(path).exists() and path.count("/") != 1:  # not a local folder and not an "org/name" hub id
        raise FileNotFoundError(f"checkpoint folder {path} not found (training not finished, or not copied here?)")
    base = json.loads(adapter.read_text())["base_model_name_or_path"] if adapter.exists() else path
    tok = AutoTokenizer.from_pretrained(base)
    model = AutoModelForSequenceClassification.from_pretrained(base, num_labels=1, torch_dtype=dtype)
    model.config.pad_token_id = tok.pad_token_id
    if adapter.exists():
        model = PeftModel.from_pretrained(model, path).merge_and_unload()
    return model.to("cuda").eval(), tok


@torch.no_grad()
def score(model, tok, records: list[dict], max_len: int, batch_size: int, desc: str) -> dict:
    """Rewards of every chosen/rejected response in both languages -> {"en_chosen": [N], ...}."""
    keys = [(lang, kind) for lang in ("en", "ar") for kind in ("chosen", "rejected")]
    ids = [(k, i, encode(tok, r[k[0]]["prompt"], r[k[0]][k[1]], max_len)) for k in keys for i, r in enumerate(records)]
    ids.sort(key=lambda x: -len(x[2]))  # similar lengths per batch, longest first so an OOM shows up at once
    out = {f"{lang}_{kind}": np.zeros(len(records)) for lang, kind in keys}
    for start in tqdm(range(0, len(ids), batch_size), desc=desc, leave=False):
        chunk = ids[start:start + batch_size]
        enc = tok.pad({"input_ids": [x[2] for x in chunk]}, return_tensors="pt").to(model.device)
        rewards = model(**enc).logits.squeeze(-1).float().cpu().numpy()
        for (k, i, _), r in zip(chunk, rewards):
            out[f"{k[0]}_{k[1]}"][i] = r
    return out


def load_records(cfg: dict, d: dict) -> list[dict]:
    """Parallel records of one dataset entry; val uses train_rm_server.load_split, so it is the same 1000 pairs."""
    split_cfg = {"data": {"root": cfg["data_root"]}, "seed": d.get("seed", 0)}
    ds = load_split(split_cfg, d["names"], d["split"], d.get("max_samples")) if all(
        n in TRAIN_DATASETS for n in d["names"]) else ConcatDataset(
        [DATASETS[n](cfg["data_root"], d["split"], mode="parallel") for n in d["names"]])
    return [ds[i] for i in range(len(ds))]


def fmt(key: str, v: tuple) -> str:
    """Rates in %, spearman / gap / margins as raw values."""
    if key in ("spearman", "gap_z") or key.startswith("abs_margin"):
        return f"{v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}]"
    return f"{100 * v[0]:.1f} [{100 * v[1]:.1f}, {100 * v[2]:.1f}]"


def main(config_path: str) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    out = Path(cfg["output_dir"])
    logger.remove()
    logger.add(lambda msg: tqdm.write(msg, end=""), colorize=True)
    logger.add(out / "evaluate.log")

    data = {name: load_records(cfg, d) for name, d in cfg["datasets"].items()}
    for name, recs in data.items():
        logger.info(f"{name}: {len(recs)} parallel pairs")

    # a cache whose length differs from the data (e.g. pairs dropped since scoring) is stale and gets re-scored
    cached = lambda f, ds: f.exists() and len(np.load(f)["en_chosen"]) == len(data[ds])
    scores = {}  # scores[model][dataset] = {"en_chosen": array, ...}
    for model_name, path in tqdm(cfg["models"].items(), desc="models"):
        files = {ds: out / "scores" / model_name / f"{ds}.npz" for ds in data}
        if all(cached(f, ds) for ds, f in files.items()):
            scores[model_name] = {ds: dict(np.load(f)) for ds, f in files.items()}
            continue
        model, tok = load_model(path, getattr(torch, cfg.get("dtype", "bfloat16")))
        scores[model_name] = {}
        for ds, recs in data.items():
            if not cached(files[ds], ds):
                files[ds].parent.mkdir(parents=True, exist_ok=True)
                np.savez(files[ds], **score(model, tok, recs, cfg["max_len"], cfg["batch_size"], f"{model_name}/{ds}"))
            scores[model_name][ds] = dict(np.load(files[ds]))
        del model
        torch.cuda.empty_cache()

    b = cfg.get("bootstrap", 1000)
    results, lines = {}, []
    for ds, recs in data.items():
        rows = {m: bootstrap([scores[m][ds]], len(recs), b, cfg.get("seed", 0)) for m in cfg["models"]}
        rows |= {f"{a} - {c}": bootstrap([scores[a][ds], scores[c][ds]], len(recs), b, cfg.get("seed", 0))
                 for a, c in cfg.get("compare", [])}
        results[ds] = {m: {k: list(v) for k, v in r.items()} for m, r in rows.items()}
        keys = list(next(iter(rows.values())))
        lines += [f"\n## {ds} ({len(recs)} pairs), rates in %, 95% bootstrap interval in brackets\n",
                  "| model | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
        lines += [f"| {m} | " + " | ".join(fmt(k, r[k]) for k in keys) + " |" for m, r in rows.items()]

    (out / "metrics.json").write_text(json.dumps(results, indent=1))
    (out / "results.md").write_text("\n".join(lines))
    logger.info("\n".join(lines))
    logger.info(f"wrote {out / 'metrics.json'} and {out / 'results.md'}")


if __name__ == "__main__":
    main(sys.argv[1])
