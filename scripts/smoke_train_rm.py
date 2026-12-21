# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "write in scripts script to smoke test train_rm by training
# for 100 epochs with very small train data to see if it will overfit or not (if you can do it on my device do it)"
"""Overfit smoke test: train with src.train_rm on a tiny train set, then score the same pairs.
Passes if train accuracy (EN and AR) reaches min_train_acc.

python scripts/smoke_train_rm.py experiments/smoke_overfit/config.yaml
"""

import sys
import yaml
from pathlib import Path
from loguru import logger

import torch
from torch.utils.data import DataLoader

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.train_rm import build_model, evaluate, load_split, main, make_collate

MIN_TRAIN_ACC = 1.0

if __name__ == "__main__":
    config_path = sys.argv[1] if len(sys.argv) > 1 else "experiments/smoke_overfit/config.yaml"
    main(config_path)

    cfg = yaml.safe_load(Path(config_path).read_text())
    model, tok = build_model(cfg, resume=Path(cfg["train"]["output_dir"]) / "final")
    model.to("cuda" if torch.cuda.is_available() else "cpu")
    train = load_split(cfg, cfg["data"]["train"], "train", cfg["data"]["max_train_samples"])  # same subset as training
    metrics = evaluate(model, DataLoader(train, cfg["train"]["eval_batch_size"], collate_fn=make_collate(tok, cfg["data"]["max_len"])))
    logger.info(f"train-set metrics after training: {metrics}")
    passed = min(metrics["acc_en"], metrics["acc_ar"]) >= MIN_TRAIN_ACC
    logger.info("OVERFIT OK" if passed else "DID NOT OVERFIT")
    sys.exit(0 if passed else 1)
