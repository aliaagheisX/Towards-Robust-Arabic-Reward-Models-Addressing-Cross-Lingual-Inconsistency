# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "inside src/plots/ write plot.py that allow me to see evals
# more easily it should read .npz it should use latex figure I added plot_style I want heatmap show both_right,
# both_wrong, only_en_right etc... I want to see forevery dataset for every model distribution of rewards as box plot
# between ar and en or gap_z, I want to see both spearman and flip more easily in plots foreach dataset and language"
# groups() from "so we can using meta and scores to draw a graph of metric vs task type (Chat, Chat Hard etc...)".
# Rewritten for "make it more easily to read ... rewards.pdf is very large to draw 3x6 plots same for aggreement,
# categories ... consistenty can be seperate three diagrams and more easily understandable"
# Models moved to the y axis (shared by the panels) and legends above the panels for "fix spacing in plots" (9 models).
# Hollow dots, direct labels, shaded quadrants and a heatmap groups.pdf for "the plots are still bad inspire from
# this" (reference figures).
# Paper names, dataset selection and tradeoff() for "it looks very bad on paper improve it make it statemenful".
# Claude Opus 5.5 (claude-opus-5-5): family colors, dots with starred best, ranked flip/spearman, horizontal groups for
# "what the hell is the pink and red and all that".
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
  tradeoff.pdf   flip vs EN accuracy and vs AR accuracy, one marker per model (up-left is better)
Which datasets, model names and panel titles: the `plot` section of the config.
"""

import sys
import json
import random
from collections import Counter
from pathlib import Path

import numpy as np
import yaml

from src.metrics import metrics
from matplotlib.colors import to_rgba
from matplotlib.lines import Line2D

from src.plots.plot_style import DIVERGING, EDGE, FAMILIES, FILL, MODEL_COLOR, plt

WIDTH = 6.3  # \textwidth in inches
NAMES, TITLES = {}, {}  # from the config's plot section


def name(m: str) -> str:
    return NAMES.get(m, m.replace("_", " "))


def title(ds: str) -> str:
    return TITLES.get(ds, ds.replace("_", " "))


def color(m: str) -> str:
    return MODEL_COLOR.get(m, "0.5")


def dots(ax, x, y, models, best, s: float = 22) -> None:
    """Hollow dot per model in its family color; the best one is a larger hollow star."""
    for xi, yi, m, b in zip(x, y, models, best):
        ax.scatter(xi, yi, s=5 * s if b else s, marker="*" if b else "o", facecolor="white", edgecolor=color(m),
                   linewidth=1.1, zorder=4 if b else 3)


def family_legend(fig, models, best: str | None = None) -> None:
    """One entry per loss family (single models are labeled next to their points), plus the star."""
    h = [Line2D([], [], ls="", marker="o", markersize=5, markerfacecolor="white", markeredgecolor=c, markeredgewidth=1.1,
                label=f) for f, (c, ms) in FAMILIES.items() if any(m in models for m in ms)]
    if best:
        h.append(Line2D([], [], ls="", marker="*", markersize=9, markerfacecolor="white", markeredgecolor="black",
                        markeredgewidth=0.8, label=best))
    fig.legend(handles=h, loc="upper center", ncol=len(h), fontsize=7, frameon=False, handletextpad=0.2, columnspacing=1.2)


def label_points(ax, x, y, texts, fontsize: float = 6.5) -> None:
    """Write each text next to its point, at the spot (8 directions, 2 distances; nearest first) that overlaps the
    other labels and points least and stays inside the axes. Call after the axes limits and the layout are final."""
    r = ax.figure.canvas.get_renderer()
    pts = ax.transData.transform(np.column_stack([x, y]))
    frame, placed = ax.get_window_extent(r), []
    ha_of = {-1: "right", 0: "center", 1: "left"}
    va_of = {-1: "top", 0: "center", 1: "bottom"}
    spots = [(d * dx, d * dy, ha_of[dx], va_of[dy]) for d in (5, 14)
             for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]]

    def area(a, b):  # overlap area of two boxes, 0 if apart
        return max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(0, min(a.y1, b.y1) - max(a.y0, b.y0))

    for (xi, yi), t in zip(zip(x, y), texts):
        best = None
        for dx, dy, ha, va in spots:
            a = ax.annotate(t, (xi, yi), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, fontsize=fontsize)
            bb = a.get_window_extent(r).expanded(1.05, 1.2)
            a.remove()
            cost = (sum(area(bb, p) for p in placed)
                    + 200 * sum(bb.x0 - 4 < px < bb.x1 + 4 and bb.y0 - 4 < py < bb.y1 + 4 for px, py in pts)
                    + 1e6 * (bb.width * bb.height - area(bb, frame)))  # outside the axes: never, if avoidable
            if best is None or cost < best[0]:
                best = (cost, (dx, dy, ha, va), bb)
            if cost == 0:
                break
        (dx, dy, ha, va), bb = best[1], best[2]
        far = max(abs(dx), abs(dy)) > 5  # far spot: thin leader line back to the point
        ax.annotate(t, (xi, yi), xytext=(dx, dy), textcoords="offset points", ha=ha, va=va, fontsize=fontsize,
                    arrowprops={"arrowstyle": "-", "color": "0.6", "linewidth": 0.5, "shrinkB": 4} if far else None)
        placed.append(bb)


def zscore(s: dict) -> dict:
    """Rewards z-scored over all four arrays of one model on one dataset (same z as gap_z)."""
    pooled = np.concatenate(list(s.values()))
    return {k: (v - pooled.mean()) / pooled.std() for k, v in s.items()}


def rows(models) -> np.ndarray:
    return np.arange(len(models))[::-1]  # first model on top


def panels(datasets, models, legend: bool = False, row_height: float = 0.19, sharey: bool = True):
    """One panel per dataset, one row per model; model names only on the first panel (shared y)."""
    fig, axes = plt.subplots(1, len(datasets), figsize=(WIDTH, 0.7 + row_height * len(models) + 0.25 * legend),
                             squeeze=False, sharey=sharey)
    for ax, ds in zip(axes[0], datasets):
        ax.set_title(title(ds), fontsize=9)
        ax.tick_params(axis="x", labelsize=7)
        ax.grid(axis="x")
    return fig, axes[0]


def model_ticks(ax, models) -> None:
    ax.set_yticks(rows(models), [name(m) for m in models], fontsize=7)
    ax.set_ylim(-0.6, len(models) - 0.4)


def save(fig, out: Path, file: str, legend: bool = False, top: float = 0.3) -> None:
    """top: inches kept free above the panels for the figure legend."""
    fig.tight_layout(rect=(0, 0, 1, 1 - top / fig.get_figheight()) if legend else None, w_pad=0.6)
    fig.savefig(out / file)
    plt.close(fig)


def bars(stats, models, datasets, key: str, scale: float, fmt: str, xlabel: str, out: Path, low: bool) -> None:
    """Ranked per panel, best on top (low: lower is better), so every panel has its own model names."""
    fig, axes = panels(datasets, models, sharey=False)
    for ax, ds in zip(axes, datasets):
        order = sorted(models, key=lambda m: stats[ds][m][key], reverse=not low)
        v = [scale * stats[ds][m][key] for m in order]
        lo = min(v) - 0.1 if key == "spearman" else 0
        ax.hlines(rows(order), lo, v, color="0.85", linewidth=0.8, zorder=1)  # thin stem from the axis to the dot
        dots(ax, v, rows(order), order, [False] * len(order), s=18)
        ax.set_xlim(lo, max(v) + 0.35 * (max(v) - lo))  # room for the value labels
        for y, x in zip(rows(order), v):
            ax.text(x, y, "  " + fmt.format(x), ha="left", va="center", fontsize=6)
        ax.set_xlabel(xlabel, fontsize=8)
        ax.set_title(title(ds), fontsize=8)  # narrow panels: 9pt titles run past the page edge
        model_ticks(ax, order)
    fig.tight_layout(w_pad=0.6)
    fig.savefig(out / f"{key}.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def accuracy(stats, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, models, legend=True)
    for ax, ds in zip(axes, datasets):
        en = [100 * stats[ds][m]["acc_en"] for m in models]
        ar = [100 * stats[ds][m]["acc_ar"] for m in models]
        ax.hlines(rows(models), ar, en, color="0.6", linewidth=1.2)
        ax.scatter(en, rows(models), color=EDGE["blue"], s=14, zorder=3, label="EN")
        ax.scatter(ar, rows(models), color=EDGE["orange"], s=14, zorder=3, label="AR")
        ax.set_xlabel("accuracy (%)", fontsize=8)
    model_ticks(axes[0], models)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=2, fontsize=8, frameon=False)
    save(fig, out, "accuracy.pdf", legend=True)


def agreement(stats, models, datasets, out: Path) -> None:
    parts = {"both right": ("both_right", FILL["green"]), "only EN right": ("only_en_right", FILL["blue"]),
             "only AR right": ("only_ar_right", FILL["orange"]), "both wrong": ("both_wrong", FILL["red"])}
    fig, axes = panels(datasets, models, legend=True)
    for ax, ds in zip(axes, datasets):
        left = np.zeros(len(models))
        for label, (key, color) in parts.items():
            v = np.array([100 * stats[ds][m][key] for m in models])
            ax.barh(rows(models), v, left=left, height=0.7, color=color, linewidth=0.5, label=label,
                    edgecolor=EDGE["red"] if key == "both_wrong" else "0.45")
            for yi, l, w in zip(rows(models), left, v):
                if w >= 10:  # narrower segments have no room for the number
                    ax.text(l + w / 2, yi, f"{w:.0f}", ha="center", va="center", fontsize=6)
            left += v
        ax.set_xlim(0, 100)
        ax.grid(False)
        ax.set_xlabel("% of pairs", fontsize=8)
    model_ticks(axes[0], models)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="upper center", ncol=4, fontsize=8, frameon=False)
    save(fig, out, "agreement.pdf", legend=True)


def boxes(ax, data: list, positions, colors, width: float = 0.35) -> None:
    box = ax.boxplot(data, positions=positions, widths=width, showfliers=False, patch_artist=True,
                     orientation="horizontal", medianprops={"color": "black", "linewidth": 0.8},
                     whiskerprops={"linewidth": 0.6}, capprops={"linewidth": 0.6})
    for patch, c in zip(box["boxes"], colors):
        patch.set(facecolor=FILL[c], edgecolor=EDGE[c], linewidth=0.6)


def margins(scores, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, models, legend=True, row_height=0.3)  # two boxes per row
    for ax, ds in zip(axes, datasets):
        z = [zscore(scores[m][ds]) for m in models]
        boxes(ax, [s["en_chosen"] - s["en_rejected"] for s in z], rows(models) + 0.19, ["blue"] * len(models))
        boxes(ax, [s["ar_chosen"] - s["ar_rejected"] for s in z], rows(models) - 0.19, ["orange"] * len(models))
        ax.axvline(0, color="0.45", linewidth=0.8)
        ax.set_xlabel("margin ($z$)", fontsize=8)
    model_ticks(axes[0], models)  # after boxplot, which resets the ticks
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=FILL[c], edgecolor=EDGE[c]) for c in ("blue", "orange")]
    fig.legend(handles, ["EN", "AR"], loc="upper center", ncol=2, fontsize=8, frameon=False)
    save(fig, out, "margins.pdf", legend=True)


def gap(scores, models, datasets, out: Path) -> None:
    fig, axes = panels(datasets, models)
    for ax, ds in zip(axes, datasets):
        z = [zscore(scores[m][ds]) for m in models]
        boxes(ax, [np.concatenate([s["ar_chosen"] - s["en_chosen"], s["ar_rejected"] - s["en_rejected"]]) for s in z],
              rows(models), ["orange"] * len(models), width=0.6)
        ax.axvline(0, color="0.45", linewidth=0.8)
        ax.set_xlabel("$z$(AR) $-$ $z$(EN)", fontsize=8)
    model_ticks(axes[0], models)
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


def tradeoff(stats, models, datasets, curve, ref: str, out: Path) -> None:
    """Flip (x) vs EN / AR accuracy (y), one row per dataset. Shaded: better / worse than `ref` on both axes.
    Points are labeled directly; the `curve` models are joined by a grey line; one star = best accuracy minus flip."""
    keys = {"acc_en": "accuracy EN (%)", "acc_ar": "accuracy AR (%)"}
    fig, axes = plt.subplots(len(datasets), len(keys), figsize=(WIDTH, 2.7 * len(datasets) + 0.3), squeeze=False)
    for i, ds in enumerate(datasets):
        for j, (key, ylabel) in enumerate(keys.items()):
            ax = axes[i, j]
            f, a = np.array([100 * stats[ds][m]["flip"] for m in models]), np.array([100 * stats[ds][m][key] for m in models])
            pad_x, pad_y = 0.2 * np.ptp(f), 0.2 * np.ptp(a)
            ax.set_xlim(f.min() - pad_x, f.max() + pad_x)
            ax.set_ylim(a.min() - pad_y, a.max() + pad_y)
            if ref in models:  # quadrants against the reference model
                fr, ar_ = 100 * stats[ds][ref]["flip"], 100 * stats[ds][ref][key]
                (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
                ax.fill_between([x0, fr], ar_, y1, color=FILL["green"], zorder=0, linewidth=0)
                ax.fill_between([fr, x1], y0, ar_, color=FILL["orange"], zorder=0, linewidth=0)
                ax.text(0.02, 0.97, f"better than {name(ref)} on both", transform=ax.transAxes, fontsize=6.5,
                        color=EDGE["green"], va="top")
                ax.text(0.98, 0.03, "worse on both", transform=ax.transAxes, fontsize=6.5, color=EDGE["orange"],
                        ha="right")
            c = [m for m in curve if m in models]
            ax.plot([100 * stats[ds][m]["flip"] for m in c], [100 * stats[ds][m][key] for m in c], color="0.6",
                    linewidth=0.9, linestyle="--", zorder=2)
            top = int(np.argmax(a - f))
            dots(ax, f, a, models, np.arange(len(models)) == top, s=26)
            ax.tick_params(labelsize=7)
            ax.grid(True)
            ax.set_xlabel("flip (%) $\\downarrow$", fontsize=8)
            ax.set_ylabel(ylabel + " $\\uparrow$", fontsize=8)
            ax.set_title(f"{title(ds)}, {ylabel.split()[1]}", fontsize=9)
    family_legend(fig, models, "best accuracy $-$ flip")
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.3 / fig.get_figheight()), w_pad=1.0)
    fig.canvas.draw()
    for i, ds in enumerate(datasets):  # labels last: they need the final layout
        for j, key in enumerate(keys):
            label_points(axes[i, j], [100 * stats[ds][m]["flip"] for m in models],
                         [100 * stats[ds][m][key] for m in models], [name(m) for m in models])
    fig.savefig(out / "tradeoff.pdf")
    plt.close(fig)


def by_group(scores, models, cfg, out: Path, datasets, ref: str, min_n: int = 100, vmax: float = 10) -> None:
    """Heatmaps, one row per dataset, one panel per metric: change vs `ref` in points, per model (rows) and group
    (columns). Blue = better than ref, orange = worse (for flip, lower is better); colors saturate at +-vmax."""
    rows = {}
    for ds in datasets:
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
    keys = {"flip": ("flip", -1), "acc_en": ("accuracy EN", 1), "acc_ar": ("accuracy AR", 1)}  # sign: +1 = higher is better
    others = [m for m in models if m != ref]
    fig, axes = plt.subplots(len(rows), len(keys), figsize=(WIDTH, (0.24 * len(others) + 0.9) * len(rows) + 0.3),
                             squeeze=False, sharey=True)
    for i, (ds, idx) in enumerate(rows.items()):
        for j, (key, (label, sign)) in enumerate(keys.items()):
            ax = axes[i, j]
            base = [metrics(scores[ref][ds], ix)[key] for ix in idx.values()]
            d = np.array([[100 * (metrics(scores[m][ds], ix)[key] - b) for ix, b in zip(idx.values(), base)] for m in others])
            ax.imshow(sign * d, cmap=DIVERGING, vmin=-vmax, vmax=vmax, aspect="auto")
            for (r, c), v in np.ndenumerate(d):
                ax.text(c, r, "0" if round(v) == 0 else f"{v:+.0f}".replace("-", "$-$"), ha="center", va="center",
                        fontsize=6.5)
            ax.set_xticks(range(len(idx)), [g.replace(" (", "\n(") for g in idx], fontsize=6.5)
            ax.set_yticks(range(len(others)), [name(m) for m in others], fontsize=7)
            ax.set_xticks(np.arange(len(idx) + 1) - 0.5, minor=True)
            ax.set_yticks(np.arange(len(others) + 1) - 0.5, minor=True)
            ax.grid(which="minor", color="white", linewidth=1.2)
            ax.grid(which="major", visible=False)
            ax.tick_params(which="both", length=0)
            for s in ax.spines.values():
                s.set_visible(False)
            ax.set_title(f"{label}" + (f" ({title(ds)})" if len(rows) > 1 else ""), fontsize=8)
    h = [plt.Rectangle((0, 0), 1, 1, facecolor=DIVERGING(1.0)), plt.Rectangle((0, 0), 1, 1, facecolor=DIVERGING(0.0))]
    fig.legend(h, [f"better than {name(ref)} (points)", "worse"], loc="upper center", ncol=2, fontsize=7, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.3 / fig.get_figheight()), w_pad=0.4)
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
    p = cfg.get("plot", {})
    NAMES.update(p.get("names", {}))
    TITLES.update(p.get("titles", {}))
    pick = lambda key: [ds for ds in p.get(key, datasets) if ds in datasets]
    shown = pick("datasets")
    bars(stats, models, shown, "flip", 100, "{:.1f}", "flip (%) $\\downarrow$", out, low=True)
    bars(stats, models, shown, "spearman", 1, "{:.2f}", "Spearman $\\uparrow$", out, low=False)  # per panel, so short
    accuracy(stats, models, shown, out)
    agreement(stats, models, shown, out)
    margins(scores, models, shown, out)
    gap(scores, models, shown, out)
    ref = p.get("reference", models[0])
    by_group(scores, models, cfg, out, pick("groups"), ref)
    ours = [m for m in models if m not in p.get("tradeoff_exclude", [])]
    tradeoff(stats, ours, pick("tradeoff"), p.get("curve", []), ref, out)
    print(f"wrote {sorted(p.name for p in out.glob('*.pdf'))} to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
