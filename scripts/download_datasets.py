"""
download sizes (Arabic + English side):
    arabpref               ~4 MB    (pref_test_ar/en.jsonl)
    m_rewardbench          ~65 MB   (arb_Arab config ~63 MB + reward-bench filtered ~2 MB)
    cultural_alignment     ~25 MB   (ArabPref train set, EN + AR in one file)
    (dpo_mix_arabic is dropped: ~20% bad Arabic translations, see docs/dataset.md)
    ultrafeedback_arabic   ~935 MB  (287 MB + 650 MB; load_dataset pulls every split of the English repo)
"""

import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.datasets import ArabPrefDataset, CulturalAlignmentDataset, MRewardBenchDataset, UltraFeedbackArabicDataset

DATASETS = {cls.NAME: cls for cls in (ArabPrefDataset, MRewardBenchDataset, CulturalAlignmentDataset, UltraFeedbackArabicDataset)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="data")
    parser.add_argument("--only", nargs="*", choices=list(DATASETS), default=list(DATASETS))
    args = parser.parse_args()
    for name in args.only:
        DATASETS[name].download(args.root)
