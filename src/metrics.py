# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "how to run eval it write command here in terminal dont run it
# but add consistency check first in evaluation". Moved out of src/evaluate.py for the prompt "inside src/plots/ write
# plot.py that allow me to see evals more easily it should read .npz", so plots need numpy/scipy only (no torch/peft).
"""Consistency and accuracy metrics on cached scores {"en_chosen": [N], "en_rejected", "ar_chosen", "ar_rejected"}."""

import numpy as np
from scipy.stats import spearmanr


def metrics(s: dict, idx: np.ndarray) -> dict:
    """Consistency first, then accuracy, on the pairs at idx."""
    m_en = s["en_chosen"][idx] - s["en_rejected"][idx]
    m_ar = s["ar_chosen"][idx] - s["ar_rejected"][idx]
    en_ok, ar_ok = m_en > 0, m_ar > 0
    en = np.concatenate([s["en_chosen"][idx], s["en_rejected"][idx]])
    ar = np.concatenate([s["ar_chosen"][idx], s["ar_rejected"][idx]])
    pooled = np.concatenate([en, ar])
    z = lambda x: (x - pooled.mean()) / pooled.std()  # z over this model's scores, both languages pooled
    return {
        "flip": np.mean(en_ok != ar_ok),
        "spearman": spearmanr(en, ar).statistic,
        "gap_z": np.mean(z(ar) - z(en)),
        "abs_margin_en": np.mean(np.abs(m_en)),
        "abs_margin_ar": np.mean(np.abs(m_ar)),
        "both_right": np.mean(en_ok & ar_ok),
        "both_wrong": np.mean(~en_ok & ~ar_ok),
        "only_en_right": np.mean(en_ok & ~ar_ok),
        "only_ar_right": np.mean(~en_ok & ar_ok),
        "acc_en": np.mean(en_ok),
        "acc_ar": np.mean(ar_ok),
    }


def bootstrap(scores: list[dict], n: int, samples: int, seed: int) -> dict:
    """Point value and 95% interval of metrics(scores[0]) - metrics(scores[1]) (or of one model), same resamples.
    No re-inference: the cached scores are reused, only the set of pairs is resampled."""
    rng = np.random.default_rng(seed)
    full = np.arange(n)
    stat = lambda idx: {k: v - (metrics(scores[1], idx)[k] if len(scores) > 1 else 0)
                        for k, v in metrics(scores[0], idx).items()}
    point = stat(full)
    draws = [stat(rng.integers(0, n, n)) for _ in range(samples)]
    return {k: (point[k], *np.percentile([d[k] for d in draws], [2.5, 97.5])) for k in point}
