# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "spawn multiple agents that see wrong samples flipped samples
# etc.. foreach dataset/category/classification ar_errors only or en_errors_only foreach like 30 samples and see if
# assumptions or observing are right or wrong it should be documented each sample outputs/{expr_name}/....md"
"""
Write error samples for manual / agent review, from the cached eval scores:
  outputs/<model>/error_analysis/<group>_samples.md

python scripts/error_samples.py experiments/eval/config.yaml --n 30

Groups: validation by source, arabpref (all categories), m_rewardbench by category.
Classes per group: ar_error_only (EN right, AR wrong), en_error_only (AR right, EN wrong), both_wrong.
Up to n random pairs per class (seed 0). Every sample shows the margins of all models, so a reviewer can see
whether a pair broke between experiments (e.g. right in 01, wrong in 02).
"""

import sys
import json
import random
import argparse
from pathlib import Path

import numpy as np
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.plots.plot import groups

CLASSES = {"ar_error_only": lambda en, ar: en & ~ar, "en_error_only": lambda en, ar: ~en & ar,
           "both_wrong": lambda en, ar: ~en & ~ar}
CUT = 700  # characters shown per text field


def records(cfg: dict, d: dict) -> list[dict]:
    """Parallel records in .npz row order (same order as src/plots/plot.py groups)."""
    recs = []
    for name in d["names"]:
        with (Path(cfg["data_root"]) / name / f"{d['split']}.jsonl").open(encoding="utf-8") as f:
            recs += [r for r in map(json.loads, filter(str.strip, f)) if r["en"] is not None and r["ar"] is not None]
    if d.get("max_samples") and d["max_samples"] < len(recs):
        recs = [recs[i] for i in random.Random(d.get("seed", 0)).sample(range(len(recs)), d["max_samples"])]
    return recs


def text(x) -> str:
    s = " / ".join(f"[{m['role']}] {m['content']}" for m in x) if isinstance(x, list) else x
    return s if len(s) <= CUT else s[:CUT] + f" …[cut, {len(s)} chars]"


def sample_md(r: dict, i: int, margins: dict) -> str:
    rows = " | ".join(f"{m}: EN {v[0][i]:+.2f}, AR {v[1][i]:+.2f}" for m, v in margins.items())
    out = [f"### {r['id']}  ({r['meta'].get('source') or r['meta'].get('category') or ''})",
           f"margins (reward chosen - rejected, > 0 = right): {rows}", ""]
    for lang in ("en", "ar"):
        s = r[lang]
        out += [f"**{lang.upper()} prompt:** {text(s['prompt'])}", "",
                f"**{lang.upper()} chosen** ({len(s['chosen'])} chars): {text(s['chosen'])}", "",
                f"**{lang.upper()} rejected** ({len(s['rejected'])} chars): {text(s['rejected'])}", ""]
    return "\n".join(out)


def main(config_path: str, n: int, datasets: list[str]) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    root, models = Path(cfg["output_dir"]), list(cfg["models"])
    for ds in datasets:
        d = cfg["datasets"][ds]
        recs, labels = records(cfg, d), groups(cfg, d)
        scores = {m: dict(np.load(root / "scores" / m / f"{ds}.npz")) for m in models}
        assert len(recs) == len(scores[models[0]]["en_chosen"]), f"{ds}: data and scores differ"
        margins = {m: (s["en_chosen"] - s["en_rejected"], s["ar_chosen"] - s["ar_rejected"]) for m, s in scores.items()}
        names = {c: f"{ds}_{c}" for c in set(labels)} if ds == "validation" or ds == "m_rewardbench" else {None: ds}
        for group, gname in names.items():
            gname = gname.lower().replace(" ", "_")
            in_group = np.ones(len(recs), bool) if group is None else labels == group
            for m in models:
                en, ar = margins[m][0] > 0, margins[m][1] > 0
                lines = [f"# {m} / {gname}: error samples", "",
                         f"{in_group.sum()} pairs in group. Classes: ar_error_only = EN right, AR wrong; "
                         "en_error_only = AR right, EN wrong; both_wrong. Up to "
                         f"{n} random pairs per class (seed 0). Texts cut at {CUT} chars.", ""]
                for cls, pick in CLASSES.items():
                    idx = np.flatnonzero(in_group & pick(en, ar))
                    chosen = sorted(random.Random(0).sample(list(idx), min(n, len(idx))))
                    lines += [f"## {cls}: {len(idx)} pairs in class, {len(chosen)} shown", ""]
                    lines += [sample_md(recs[i], i, margins) for i in chosen]
                path = root.parent / m / "error_analysis" / f"{gname}_samples.md"
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("\n".join(lines), encoding="utf-8")
                print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("config")
    parser.add_argument("--n", type=int, default=30)
    parser.add_argument("--datasets", nargs="*", default=["validation", "arabpref", "m_rewardbench"])
    args = parser.parse_args()
    main(args.config, args.n, args.datasets)
