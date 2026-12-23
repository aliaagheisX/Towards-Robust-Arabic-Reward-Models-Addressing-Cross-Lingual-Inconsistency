# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "so run again and drop M-RewardBench samples from dataset and
# by hand now from scores"
"""
Drop M-RewardBench pairs whose prompt is in the training data from an already downloaded test.jsonl and from the
cached eval scores (same rows of every <scores>/*/m_rewardbench.npz), so nothing has to be re-scored. Safe to re-run.

python scripts/drop_mrb_overlap.py --root data --scores outputs/eval/scores
"""

import sys
import argparse
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.datasets import MRewardBenchDataset
from src.datasets.utils import read_jsonl, write_jsonl

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="data")
    parser.add_argument("--scores", default="outputs/eval/scores")
    args = parser.parse_args()

    path = Path(args.root) / MRewardBenchDataset.NAME / "test.jsonl"
    records = read_jsonl(path)
    kept = MRewardBenchDataset.drop_training_overlap(records, args.root)
    write_jsonl(path, kept)

    # .npz rows = parallel records in file order (src/evaluate.py load_records)
    ids = {r["id"] for r in kept}
    parallel = [r for r in records if r["en"] is not None and r["ar"] is not None]
    keep = np.array([r["id"] in ids for r in parallel])
    for f in sorted(Path(args.scores).glob("*/m_rewardbench.npz")):
        s = dict(np.load(f))
        n = len(s["en_chosen"])
        if n == keep.sum():
            print(f"{f}: already {n} rows")
        elif n == len(keep):
            np.savez(f, **{k: v[keep] for k, v in s.items()})
            print(f"{f}: {n} -> {keep.sum()} rows")
        else:
            raise ValueError(f"{f} has {n} rows, data has {len(keep)} parallel pairs: scores are from other data")
