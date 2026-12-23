# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "inside src/plots/ write plot.py that allow me to see evals
# more easily it should read .npz it should use latex figure I added plot_style I want heatmap show both_right,
# both_wrong, only_en_right etc... I want to see forevery dataset for every model distribution of rewards as box plot
# between ar and en or gap_z, I want to see both spearman and flip more easily in plots foreach dataset and language"
# groups() from "so we can using meta and scores to draw a graph of metric vs task type (Chat, Chat Hard etc...)".
# Rewritten for "make it more easily to read ... rewards.pdf is very large to draw 3x6 plots same for aggreement,
# categories ... consistenty can be seperate three diagrams and more easily understandable"
"""
python -m src.plots.plot experiments/eval/config.yaml

Reads the scores cached by src/evaluate.py (output_dir/scores/<model>/<dataset>.npz), writes output_dir/plots/*.pdf,
one panel per dataset (point values; the bootstrap intervals are in results.md):
  flip.pdf       flip rate per model
  spearman.pdf   Spearman of EN vs AR rewards per model
  accuracy.pdf   EN and AR accuracy per model, joined by a line (the line length is the language gap)
  agreement.pdf  100% bars: both right / only EN right / only AR right / both wrong
  margins.pdf    box plots of the margin z(chosen) - z(rejected), EN next to AR (> 0 means the pair is right)
  gap.pdf        box plots of z(AR) - z(EN) of the same response (0 = same reward in both languages)
  groups.pdf     flip / accuracy EN / accuracy AR per group: source dataset for validation, meta.category for test
                 sets (needs the jsonl files in data_root that the scores were computed from)
"""

import sys
import json
import random
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

from src.metrics import metrics
from src.plots.plot_style import EDGE, FILL, plt

COLORS = ["0.6", EDGE["blue"], EDGE["orange"], EDGE["green"], "0.35", "black"]  # one per model, in config order
MARKERS = ["o", "s", "^", "D", "x", "+"]
WIDTH = 6.3  # \textwidth in inches


def zscore(s: dict) -> dict:
    """Rewards z-scored over all four arrays of one model on one dataset (same z as gap_z)."""
    pooled = np.concatenate(list(s.values()))
    return {k: (v - pooled.mean()) / pooled.std() for k, v in s.items()}


def panels(datasets, height=2.4, **kw):
    fig, axes = plt.subplots(1, len(datasets), figsize=(WIDTH, height), squeeze=False, **kw)
    for ax, ds in zip(axes[0], datasets):
        ax.set_title(ds.replace("_", " "), fontsize=10)
    return fig, axes[0]


def model_ticks(ax, models) -> None:
    ax.set_xticks(range(len(models)), [m.replace("_", " ") for m in models], rotation=55, ha="right", fontsize=7)


def save(fig, out: Path, name: str) -> None:
    fig.tight_layout()
    fig.savefig(out / name)
    plt.close(fig)


def bars(stats, models, datasets, key: str, scale: float, fmt: str, ylabel: str, out: Path) -> None:
    fig, axes = panels(datasets)
    for ax, ds in zip(axes, datasets):
        v = [scale * stats[ds][m][key] for m in models]
        ax.bar(range(len(models)), v, color=[FILL["blue"] if c != "0.6" else "0.92" for c in COLORS[:len(models)]],
               edgecolor=COLORS[:len(models)])
        for x, y in enumerate(v):
            ax.text(x, y, fmt.format(y), ha="center", va="bottom", fontsize=7)
        model_ticks(ax, models)
        ax.grid(axis="y")
        if key == "spearman":
            ax.set_ylim(min(v) - 0.1, 1.02)
    axes[0].set_ylabel(ylabel)
    save(fig, out, f"{key}.pdf")


def accuracy(stats, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, sharey=True)
    for ax, ds in zip(axes, datasets):
        en = [100 * stats[ds][m]["acc_en"] for m in models]
        ar = [100 * stats[ds][m]["acc_ar"] for m in models]
        x = np.arange(len(models))
        ax.vlines(x, ar, en, color="0.6", linewidth=1.2)
        ax.scatter(x, en, color=EDGE["blue"], s=18, zorder=3, label="EN")
        ax.scatter(x, ar, color=EDGE["orange"], s=18, zorder=3, label="AR")
        model_ticks(ax, models)
        ax.grid(axis="y")
    axes[0].set_ylabel("accuracy (%)")
    axes[-1].legend(fontsize=8, frameon=False, loc="lower right")
    save(fig, out, "accuracy.pdf")


def agreement(stats, models, datasets, out: Path) -> None:
    parts = {"both right": ("both_right", FILL["green"]), "only EN right": ("only_en_right", FILL["blue"]),
             "only AR right": ("only_ar_right", FILL["orange"]), "both wrong": ("both_wrong", "0.85")}
    fig, axes = panels(datasets, height=2.6, sharey=True)
    y = np.arange(len(models))[::-1]
    for ax, ds in zip(axes, datasets):
        left = np.zeros(len(models))
        for label, (key, color) in parts.items():
            v = np.array([100 * stats[ds][m][key] for m in models])
            ax.barh(y, v, left=left, color=color, edgecolor="0.45", linewidth=0.5, label=label)
            for yi, l, w in zip(y, left, v):
                if w >= 6:
                    ax.text(l + w / 2, yi, f"{w:.0f}", ha="center", va="center", fontsize=7)
            left += v
        ax.set_xlim(0, 100)
        ax.set_xlabel("% of pairs", fontsize=8)
    axes[0].set_yticks(y, [m.replace("_", " ") for m in models], fontsize=7)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=4, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig(out / "agreement.pdf")
    plt.close(fig)


def boxes(ax, data: list, positions, colors) -> None:
    box = ax.boxplot(data, positions=positions, widths=0.35, showfliers=False, patch_artist=True,
                     medianprops={"color": "black", "linewidth": 0.8})
    for patch, c in zip(box["boxes"], colors):
        patch.set(facecolor=FILL[c], edgecolor=EDGE[c])


def margins(scores, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, sharey=True)
    x = np.arange(len(models))
    for ax, ds in zip(axes, datasets):
        z = [zscore(scores[m][ds]) for m in models]
        boxes(ax, [s["en_chosen"] - s["en_rejected"] for s in z], x - 0.2, ["blue"] * len(models))
        boxes(ax, [s["ar_chosen"] - s["ar_rejected"] for s in z], x + 0.2, ["orange"] * len(models))
        ax.axhline(0, color="0.45", linewidth=0.8)
        model_ticks(ax, models)
        ax.grid(axis="y")
    axes[0].set_ylabel("margin ($z$)")
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=FILL[c], edgecolor=EDGE[c]) for c in ("blue", "orange")]
    axes[-1].legend(handles, ["EN", "AR"], fontsize=8, frameon=False)
    save(fig, out, "margins.pdf")


def gap(scores, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, sharey=True)
    for ax, ds in zip(axes, datasets):
        z = [zscore(scores[m][ds]) for m in models]
        boxes(ax, [np.concatenate([s["ar_chosen"] - s["en_chosen"], s["ar_rejected"] - s["en_rejected"]]) for s in z],
              np.arange(len(models)), ["orange"] * len(models))
        ax.axhline(0, color="0.45", linewidth=0.8)
        model_ticks(ax, models)
        ax.grid(axis="y")
    axes[0].set_ylabel("$z$(AR) $-$ $z$(EN), same response")
    save(fig, out, "gap.pdf")


def groups(cfg, d: dict) -> np.ndarray:
    """Group label of every scored pair, in .npz row order (= src/evaluate.py load_records):
    the source dataset for validation, meta.category for test sets."""
    recs = []
    for name in d["names"]:
        with (Path(cfg["data_root"]) / name / f"{d['split']}.jsonl").open(encoding="utf-8") as f:
            rows = [json.loads(line) for line in f if line.strip()]
        recs += [(name if d["split"] != "test" else r["meta"].get("category") or "", r) for r in rows
                 if r["en"] is not None and r["ar"] is not None]
    if d.get("max_samples") and d["max_samples"] < len(recs):  # same sample as train_rm_server.load_split
        recs = [recs[i] for i in random.Random(d.get("seed", 0)).sample(range(len(recs)), d["max_samples"])]
    return np.array([label for label, _ in recs])


def by_group(scores, models, cfg, out: Path, min_n: int = 100) -> None:
    """Dot plot: one row of panels per dataset, y = group (n pairs), x = metric, one marker per model."""
    rows = {}
    for ds in scores[models[0]]:
        d = cfg["datasets"][ds]
        try:
            labels = groups(cfg, d)
        except (OSError, json.JSONDecodeError) as e:
            print(f"skip {ds} in groups.pdf: {e}")
            continue
        if len(labels) != len(scores[models[0]][ds]["en_chosen"]):
            print(f"skip {ds} in groups.pdf: {len(labels)} pairs in data_root, {len(scores[models[0]][ds]['en_chosen'])} scored")
            continue
        n = Counter(labels)
        labels = np.array([c if c and n[c] >= min_n else "other" for c in labels])
        names = sorted(set(labels), key=lambda c: (c == "other", -np.sum(labels == c)))
        rows[ds] = {f"{c.replace('_', ' ')} ({np.sum(labels == c)})": np.flatnonzero(labels == c) for c in names}
    keys = {"flip": "flip (%)", "acc_en": "accuracy EN (%)", "acc_ar": "accuracy AR (%)"}
    fig, axes = plt.subplots(len(rows), len(keys), figsize=(WIDTH, 0.32 * sum(map(len, rows.values())) + 1.4 * len(rows)),
                             squeeze=False, sharex="col", gridspec_kw={"height_ratios": [len(g) + 1 for g in rows.values()]})
    for i, (ds, idx) in enumerate(rows.items()):
        y = np.arange(len(idx))[::-1]
        for j, key in enumerate(keys):
            ax = axes[i, j]
            for k, m in enumerate(models):
                ax.scatter([100 * metrics(scores[m][ds], ix)[key] for ix in idx.values()], y, s=16,
                           color=COLORS[k], marker=MARKERS[k], label=m.replace("_", " "))
            ax.set_yticks(y, list(idx) if j == 0 else [], fontsize=7)
            ax.grid(axis="x")
            ax.set_ylim(-0.6, len(idx) - 0.4)
            if i == len(rows) - 1:
                ax.set_xlabel(keys[key], fontsize=8)
        axes[i, 0].set_title(ds.replace("_", " "), fontsize=9, loc="left")
    fig.legend(*axes[0, 0].get_legend_handles_labels(), loc="upper center", ncol=len(models), fontsize=7,
               frameon=False, handletextpad=0.1, columnspacing=0.8)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / fig.get_figheight()))
    fig.savefig(out / "groups.pdf")
    plt.close(fig)


def main(config_path: str) -> None:
    cfg = yaml.safe_load(Path(config_path).read_text())
    root = Path(cfg["output_dir"])
    models = list(cfg["models"])
    datasets = [ds for ds in cfg["datasets"] if all((root / "scores" / m / f"{ds}.npz").exists() for m in models)]
    print(f"plotting {datasets}; not scored yet: {[ds for ds in cfg['datasets'] if ds not in datasets]}")
    scores = {m: {ds: dict(np.load(root / "scores" / m / f"{ds}.npz")) for ds in datasets} for m in models}
    stats = {ds: {m: metrics(scores[m][ds], np.arange(len(scores[m][ds]["en_chosen"]))) for m in models}
             for ds in datasets}
    out = root / "plots"
    out.mkdir(parents=True, exist_ok=True)
    bars(stats, models, datasets, "flip", 100, "{:.1f}", "flip (%) $\\downarrow$", out)
    bars(stats, models, datasets, "spearman", 1, "{:.2f}", "Spearman EN vs AR $\\uparrow$", out)
    accuracy(stats, models, datasets, out)
    agreement(stats, models, datasets, out)
    margins(scores, models, datasets, out)
    gap(scores, models, datasets, out)
    by_group(scores, models, cfg, out)
    print(f"wrote {sorted(p.name for p in out.glob('*.pdf'))} to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
