# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "I dont understand why I need to run reval just to compare
# when I already have all scores I need" / "so divide it into two one for compare and one for eval".
# Report part moved out of src/evaluate.py so it runs on cached scores without torch/peft/transformers or a GPU.
"""
Build the comparison tables from the scores cached by src/evaluate.py (output_dir/scores/<model>/<dataset>.npz).

python -m src.compare experiments/eval/config.yaml

Per model and dataset: consistency and accuracy metrics with 95% paired-bootstrap intervals, and the differences
listed under `compare`. Writes output_dir/metrics.json and output_dir/results.md.
"""

import sys
import json
from pathlib import Path

import numpy as np
import yaml
from loguru import logger

from src.metrics import bootstrap


def fmt(key: str, v: tuple) -> str:
    """Rates in %, spearman / gap / margins as raw values."""
    if key in ("spearman", "gap_z") or key.startswith("abs_margin"):
        return f"{v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}]"
    return f"{100 * v[0]:.1f} [{100 * v[1]:.1f}, {100 * v[2]:.1f}]"


def main(config_path: str) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    out = Path(cfg["output_dir"])
    files = {m: {ds: out / "scores" / m / f"{ds}.npz" for ds in cfg["datasets"]} for m in cfg["models"]}
    missing = [str(f) for fs in files.values() for f in fs.values() if not f.exists()]
    if missing:
        sys.exit(f"not scored yet, run python -m src.evaluate {config_path} first:\n" + "\n".join(missing))
    scores = {m: {ds: dict(np.load(f)) for ds, f in fs.items()} for m, fs in files.items()}

    b = cfg.get("bootstrap", 1000)
    results, lines = {}, []
    for ds in cfg["datasets"]:
        n = len(scores[next(iter(cfg["models"]))][ds]["en_chosen"])
        rows = {m: bootstrap([scores[m][ds]], n, b, cfg.get("seed", 0)) for m in cfg["models"]}
        rows |= {f"{a} - {c}": bootstrap([scores[a][ds], scores[c][ds]], n, b, cfg.get("seed", 0))
                 for a, c in cfg.get("compare", [])}
        results[ds] = {m: {k: list(v) for k, v in r.items()} for m, r in rows.items()}
        keys = list(next(iter(rows.values())))
        lines += [f"\n## {ds} ({n} pairs), rates in %, 95% bootstrap interval in brackets\n",
                  "| model | " + " | ".join(keys) + " |", "|---" * (len(keys) + 1) + "|"]
        lines += [f"| {m} | " + " | ".join(fmt(k, r[k]) for k in keys) + " |" for m, r in rows.items()]

    (out / "metrics.json").write_text(json.dumps(results, indent=1))
    (out / "results.md").write_text("\n".join(lines))
    logger.info("\n".join(lines))
    logger.info(f"wrote {out / 'metrics.json'} and {out / 'results.md'}")


if __name__ == "__main__":
    main(sys.argv[1])
