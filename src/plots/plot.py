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
# Claude Opus 5.6 (claude-opus-5-6): tradeoff() without the star, same y scale for EN and AR, for "in figure one, the scale
# of both En and Ar graph also it's not clear what do we want to visualize as there is a STAR in weird accuracies".
# One marker per model in the legend instead of labels in tradeoff(), for "the graph contains a lot of text and also some
# of them is not aligned, and what is the line from the green dot ?".
# bars() draws horizontal bars from 0 instead of dots for "split the figures of flip rate and spearman correlation into two
# figures each with its own caption, and make each plot in each figure horizontal histogram"; then vertical bars for "make
# the y-axis of the plots to be flip rate or spearman correliation , and remove the arrow next to them !".
# accuracy() as a 2x2 grid with a shared scale, ranked by gap, with the gap written next to each line, for "i want to
# visualize the language gap , what else can we do to figure 4 to be clearer ?".
# agreement() as a 2x2 grid, and pies(), for "redraw figure 5 and also add new figure to be the 3 pies"; first colors kept
# for "change the color of fig5 and 6 to be as same as before".
# margins() shows the medians like accuracy() (shared code: dumbbell()) for "redraw figure 8 and update its caption".
# gap() as one dot (mean) and band (middle 50%) per model for "redraw figure 9 and fix figure 1 caption".
"""
python -m src.plots.plot experiments/eval/config.yaml

Reads the scores cached by src/evaluate.py (output_dir/scores/<model>/<dataset>.npz), writes output_dir/plots/*.pdf,
one panel per dataset (point values; the bootstrap intervals are in results.md):
  flip.pdf       flip rate per model
  spearman.pdf   Spearman of EN vs AR rewards per model
  accuracy.pdf   EN and AR accuracy per model, joined by a line labeled with the language gap
  agreement.pdf  100% bars: both right / only EN right / only AR right / both wrong
  pies.pdf       the same four parts as pies, for the few models in the config's plot.pies
  margins.pdf    median EN and AR margin z(chosen) - z(rejected), joined by a line labeled with the difference
  gap.pdf        z(AR) - z(EN) of the same response (0 = same reward in both languages): mean and middle 50%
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

from src.plots.plot_style import DIVERGING, EDGE, FILL, MODEL_COLOR, MODEL_MARKER, plt

WIDTH = 6.3  # \textwidth in inches
NAMES, TITLES = {}, {}  # from the config's plot section


def name(m: str) -> str:
    return NAMES.get(m, m.replace("_", " "))


def title(ds: str) -> str:
    return TITLES.get(ds, ds.replace("_", " "))


def color(m: str) -> str:
    return MODEL_COLOR.get(m, "0.5")


def zscore(s: dict) -> dict:
    """Rewards z-scored over all four arrays of one model on one dataset (same z as gap_z)."""
    pooled = np.concatenate(list(s.values()))
    return {k: (v - pooled.mean()) / pooled.std() for k, v in s.items()}


def rows(models) -> np.ndarray:
    return np.arange(len(models))[::-1]  # first model on top


def model_ticks(ax, models) -> None:
    ax.set_yticks(rows(models), [name(m) for m in models], fontsize=7)
    ax.set_ylim(-0.6, len(models) - 0.4)


def bars(stats, models, datasets, key: str, scale: float, fmt: str, ylabel: str, out: Path, low: bool) -> None:
    """2 panels per row, ranked per panel, best on the left (low: lower is better), same y scale in all panels."""
    n = (len(datasets) + 1) // 2
    fig, axes = plt.subplots(n, 2, figsize=(WIDTH, 2.5 * n), squeeze=False, sharey=True)
    for ax in axes.flat[len(datasets):]:
        ax.set_visible(False)
    for ax, ds in zip(axes.flat, datasets):
        order = sorted(models, key=lambda m: stats[ds][m][key], reverse=not low)
        v = [scale * stats[ds][m][key] for m in order]
        ax.bar(range(len(order)), v, width=0.7, color=[color(m) for m in order])
        for x, y in enumerate(v):
            ax.annotate(fmt.format(y), (x, y), xytext=(0, 2), textcoords="offset points", ha="center", fontsize=7)
        ax.set_title(title(ds), fontsize=9)
        ax.set_ylabel(ylabel, fontsize=8)
        ax.tick_params(axis="y", labelsize=7, labelleft=True)
        ax.set_xticks(range(len(order)), [name(m) for m in order], fontsize=7, rotation=40, ha="right",
                      rotation_mode="anchor")
        ax.grid(axis="y")
    ax.set_ylim(0, 1.1 * max(scale * stats[ds][m][key] for ds in datasets for m in models))  # room for the values
    fig.tight_layout(w_pad=1.5)
    fig.savefig(out / f"{key}.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def dumbbell(values, models, datasets, fmt: str, xlabel: str, xticks, xlim, out: Path) -> None:
    """values[ds][m] = (EN, AR), joined by a line labeled EN - AR. 2 panels per row, same x scale; models ranked by the
    size of the difference (smallest on top)."""
    n = (len(datasets) + 1) // 2
    fig, axes = plt.subplots(n, 2, figsize=(WIDTH, (0.7 + 0.17 * len(models)) * n + 0.3), squeeze=False, sharex=True)
    for ax in axes.flat[len(datasets):]:
        ax.set_visible(False)
    for ax, ds in zip(axes.flat, datasets):
        order = sorted(models, key=lambda m: abs(values[ds][m][0] - values[ds][m][1]))
        for y, m in zip(rows(order), order):
            en, ar = values[ds][m]
            ax.plot([ar, en], [y, y], color=color(m), linewidth=2.5, alpha=0.5, solid_capstyle="butt", zorder=2)
            ax.scatter(ar, y, s=22, facecolor="white", edgecolor=color(m), linewidth=1.2, zorder=3)
            ax.scatter(en, y, s=22, color=color(m), linewidth=1.2, zorder=3)
            ax.annotate(fmt.format(en - ar).replace("-", "$-$"), (max(en, ar), y), xytext=(6, 0), textcoords="offset points", va="center",
                        fontsize=7)
        ax.set_title(title(ds), fontsize=9)
        ax.set_xlabel(xlabel, fontsize=8)
        ax.tick_params(axis="x", labelsize=7, labelbottom=True)
        ax.grid(axis="x")
        model_ticks(ax, order)
    ax.set_xticks(xticks)
    ax.set_xlim(xlim)
    h = [ax.scatter([], [], s=22, facecolor=f, edgecolor="0.3", linewidth=1.2) for f in ("white", "0.3")]
    fig.legend(h, ["Arabic", "English"], loc="upper center", ncol=2, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / fig.get_figheight()), w_pad=1.5)
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def accuracy(stats, models, datasets, out: Path) -> None:
    values = {ds: {m: (100 * stats[ds][m]["acc_en"], 100 * stats[ds][m]["acc_ar"]) for m in models} for ds in datasets}
    dumbbell(values, models, datasets, "{:.1f}", "Accuracy (%)", range(65, 101, 5), (62.5, 104), out / "accuracy.pdf")


# label: (metric, fill, outline); blue + orange = the languages disagree, so they add up to the flip rate
PARTS = {"both right": ("both_right", FILL["green"], "0.45"), "only EN right": ("only_en_right", FILL["blue"], "0.45"),
         "only AR right": ("only_ar_right", FILL["orange"], "0.45"), "both wrong": ("both_wrong", FILL["red"], EDGE["red"])}


def parts_legend(fig) -> None:
    h = [plt.Rectangle((0, 0), 1, 1, facecolor=c, edgecolor=e, linewidth=0.5) for _, c, e in PARTS.values()]
    fig.legend(h, list(PARTS), loc="upper center", ncol=4, fontsize=8, frameon=False)


def agreement(stats, models, datasets, out: Path) -> None:
    """100% bars, 2 panels per row, ranked by both right (best on top)."""
    n = (len(datasets) + 1) // 2
    fig, axes = plt.subplots(n, 2, figsize=(WIDTH, (0.7 + 0.17 * len(models)) * n + 0.3), squeeze=False)
    for ax in axes.flat[len(datasets):]:
        ax.set_visible(False)
    for ax, ds in zip(axes.flat, datasets):
        order = sorted(models, key=lambda m: stats[ds][m]["both_right"], reverse=True)
        left = np.zeros(len(order))
        for key, fill, edge in PARTS.values():
            v = np.array([100 * stats[ds][m][key] for m in order])
            ax.barh(rows(order), v, left=left, height=0.75, color=fill, edgecolor=edge, linewidth=0.5)
            for y, l, w in zip(rows(order), left, v):
                if w >= 4:  # narrower parts have no room for the number
                    ax.text(l + w / 2, y, f"{w:.0f}", ha="center", va="center", fontsize=6.5)
            left += v
        ax.set_xlim(0, 100)
        ax.set_title(title(ds), fontsize=9)
        ax.set_xlabel("Share of pairs (%)", fontsize=8)
        ax.tick_params(axis="x", labelsize=7)
        model_ticks(ax, order)
    parts_legend(fig)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.25 / fig.get_figheight()), w_pad=1.5)
    fig.savefig(out / "agreement.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def pies(stats, models, ds: str, out: Path) -> None:
    fig, axes = plt.subplots(1, len(models), figsize=(WIDTH, 2.7), squeeze=False)
    for ax, m in zip(axes[0], models):
        v = [100 * stats[ds][m][key] for key, _, _ in PARTS.values()]
        wedges, _ = ax.pie(v, colors=[c for _, c, _ in PARTS.values()], startangle=90, counterclock=False)
        for w, x, (_, _, edge) in zip(wedges, v, PARTS.values()):  # numbers outside: thin slices have no room inside
            w.set(edgecolor=edge, linewidth=0.6)
            a = np.deg2rad((w.theta1 + w.theta2) / 2)
            ax.text(1.2 * np.cos(a), 1.2 * np.sin(a), f"{x:.1f}", ha="center", va="center", fontsize=8)
        ax.set_title(name(m), fontsize=9, pad=8)
    parts_legend(fig)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.45 / fig.get_figheight()))
    fig.savefig(out / "pies.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


def margins(scores, models, datasets, out: Path) -> None:
    values = {ds: {} for ds in datasets}
    for ds in datasets:
        for m in models:
            z = zscore(scores[m][ds])
            values[ds][m] = tuple(np.median(z[f"{l}_chosen"] - z[f"{l}_rejected"]) for l in ("en", "ar"))
    dumbbell(values, models, datasets, "{:.2f}", "Median margin ($z$)", np.arange(0, 2.1, 0.5), (0, 2.4), out / "margins.pdf")


def gap(scores, models, datasets, out: Path) -> None:
    """2 panels per row, same x scale; models ranked by the size of the mean (closest to 0 on top)."""
    n = (len(datasets) + 1) // 2
    fig, axes = plt.subplots(n, 2, figsize=(WIDTH, (0.7 + 0.17 * len(models)) * n), squeeze=False, sharex=True)
    for ax in axes.flat[len(datasets):]:
        ax.set_visible(False)
    for ax, ds in zip(axes.flat, datasets):
        d = {}
        for m in models:
            z = zscore(scores[m][ds])
            d[m] = np.concatenate([z["ar_chosen"] - z["en_chosen"], z["ar_rejected"] - z["en_rejected"]])
        order = sorted(models, key=lambda m: abs(d[m].mean()))
        ax.axvline(0, color="0.45", linewidth=0.8, zorder=1)
        for y, m in zip(rows(order), order):
            lo, hi = np.percentile(d[m], [25, 75])
            ax.plot([lo, hi], [y, y], color=color(m), linewidth=5, alpha=0.3, solid_capstyle="butt", zorder=2)
            ax.scatter(d[m].mean(), y, s=22, color=color(m), zorder=3)
            ax.annotate(f"{round(d[m].mean(), 2) + 0:.2f}".replace("-", "$-$"), (hi, y), xytext=(6, 0), textcoords="offset points",
                        va="center", fontsize=7)
        ax.set_title(title(ds), fontsize=9)
        ax.set_xlabel("$z$(AR) $-$ $z$(EN)", fontsize=8)
        ax.tick_params(axis="x", labelsize=7, labelbottom=True)
        ax.grid(axis="x")
        model_ticks(ax, order)
    ax.set_xlim(right=ax.get_xlim()[1] + 0.15)  # room for the numbers
    fig.tight_layout(w_pad=1.5)
    fig.savefig(out / "gap.pdf", bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)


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
    One marker per model (legend); the `curve` models are joined by a grey line. EN and AR share the y scale."""
    keys = {"acc_en": "English", "acc_ar": "Arabic"}
    fig, axes = plt.subplots(len(datasets), len(keys), figsize=(WIDTH, 2.9 * len(datasets) + 0.3), squeeze=False)
    for i, ds in enumerate(datasets):
        both = 100 * np.array([[stats[ds][m][k] for m in models] for k in keys])
        for j, (key, lang) in enumerate(keys.items()):
            ax = axes[i, j]
            f, a = np.array([100 * stats[ds][m]["flip"] for m in models]), np.array([100 * stats[ds][m][key] for m in models])
            pad_x, pad_y = 0.2 * np.ptp(f), 0.12 * np.ptp(both)
            ax.set_xlim(f.min() - pad_x, f.max() + pad_x)
            ax.set_ylim(both.min() - pad_y, both.max() + pad_y)
            if ref in models:  # quadrants against the reference model
                fr, ar_ = 100 * stats[ds][ref]["flip"], 100 * stats[ds][ref][key]
                (x0, x1), (y0, y1) = ax.get_xlim(), ax.get_ylim()
                ax.fill_between([x0, fr], ar_, y1, color=FILL["green"], zorder=0, linewidth=0)
                ax.fill_between([fr, x1], y0, ar_, color=FILL["orange"], zorder=0, linewidth=0)
                ax.text(0.02, 0.97, f"better than {name(ref)} on both", transform=ax.transAxes, fontsize=7,
                        color=EDGE["green"], va="top")
                ax.text(0.98, 0.03, "worse on both", transform=ax.transAxes, fontsize=7, color=EDGE["orange"], ha="right")
            c = [m for m in curve if m in models]
            ax.plot([100 * stats[ds][m]["flip"] for m in c], [100 * stats[ds][m][key] for m in c], color="0.6",
                    linewidth=0.9, linestyle="--", zorder=2, label="increasing $\\lambda$")
            for x, y, m in zip(f, a, models):
                ax.scatter(x, y, s=34, marker=MODEL_MARKER.get(m, "o"), color=color(m), edgecolor="white", linewidth=0.5,
                           zorder=3, label=name(m))
            ax.tick_params(labelsize=7)
            ax.grid(True)
            ax.set_xlabel("flip (%) $\\downarrow$", fontsize=8)
            ax.set_ylabel(f"{lang} accuracy (%) $\\uparrow$", fontsize=8)
            ax.set_title(f"{title(ds)}, {lang}", fontsize=9)
    h, l = axes[0, 0].get_legend_handles_labels()
    fig.legend(h[1:] + h[:1], l[1:] + l[:1], loc="upper center", ncol=4, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0, 1, 1 - 0.45 / fig.get_figheight()), w_pad=1.5)
    fig.savefig(out / "tradeoff.pdf", bbox_inches="tight", pad_inches=0.02)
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
    if not rows:
        return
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
    bars(stats, models, shown, "flip", 100, "{:.1f}", "Flip rate (%)", out, low=True)
    bars(stats, models, shown, "spearman", 1, "{:.2f}", "Spearman correlation", out, low=False)
    accuracy(stats, models, shown, out)
    agreement(stats, models, shown, out)
    if "pies" in p and p["pies"]["dataset"] in datasets:
        pies(stats, [m for m in p["pies"]["models"] if m in models], p["pies"]["dataset"], out)
    margins(scores, models, shown, out)
    gap(scores, models, shown, out)
    ref = p.get("reference", models[0])
    by_group(scores, models, cfg, out, pick("groups"), ref)
    ours = [m for m in models if m not in p.get("tradeoff_exclude", [])]
    tradeoff(stats, ours, pick("tradeoff"), p.get("curve", []), ref, out)
    print(f"wrote {sorted(p.name for p in out.glob('*.pdf'))} to {out}")


if __name__ == "__main__":
    main(sys.argv[1])
