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

import yaml
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.datasets import ArabPrefDataset, CulturalAlignmentDataset, CulturalAlignmentFilter, MRewardBenchDataset, UltraFeedbackArabicDataset

# m_rewardbench last: it drops pairs whose prompt is in the training sets
DATASETS = {cls.NAME: cls for cls in (ArabPrefDataset, CulturalAlignmentDataset, UltraFeedbackArabicDataset, MRewardBenchDataset)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default="data")
    parser.add_argument("--only", nargs="*", choices=list(DATASETS), default=list(DATASETS))
    parser.add_argument("--filter-by-embedding-model", action="store_true",
                        help="LaBSE-filter existing cultural_alignment splits")
    parser.add_argument("--labse-config", type=Path, help="YAML with CulturalAlignmentFilter arguments (model_name, threshold, ...)")
    args = parser.parse_args()
    if args.filter_by_embedding_model:
        options = yaml.safe_load(args.labse_config.read_text()) if args.labse_config else {}
        CulturalAlignmentFilter(**options).filter_by_embedding_model(args.root)
        sys.exit(0)
    for name in args.only:
        DATASETS[name].download(args.root)
