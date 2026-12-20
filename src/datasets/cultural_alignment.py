# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "so do 3 and add docs/dataset.md with very small
# paragrpah on this ... and also run download of cultulral_alignment"
"""ArabPref training set: culture-aware preference pairs, parallel English / MSA Arabic. Training data.

* Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo, split train (31,060 rows)
  https://huggingface.co/datasets/Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo

The file holds 15,530 English rows followed by the 15,530 Arabic translations in the
same order, so row i pairs with row i + 15,530 (checked: same country/category/aspect).
Pairs whose prompt also appears in the ArabPref test set are dropped (leakage).
Writes train (95%) and validation (5%, fixed seed).

Each record on disk (data/cultural_alignment/<split>.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta": {...}}
"""

import json
import random
from pathlib import Path

from datasets import load_dataset
from loguru import logger
from torch.utils.data import Dataset


class CulturalAlignmentDataset(Dataset):
    NAME = "cultural_alignment"
    SPLITS = ("train", "validation")
    REPO = "Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo"
    TEST_REPO = "Skywalker-Harrison-mbz/ArabPref"
    VALIDATION_FRACTION = 0.05
    SEED = 0

    def __init__(self, root: str | Path = "data", split: str = "train", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run CulturalAlignmentDataset.download() first")
        with path.open(encoding="utf-8") as f:
            self.records = [json.loads(line) for line in f if line.strip()]
        self.mode = mode

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, index: int) -> dict:
        record = self.records[index]
        if self.mode == "parallel":
            return record
        return {"id": record["id"], "lang": self.mode, **record[self.mode], "meta": record["meta"]}

    @staticmethod
    def _side(row: dict) -> dict:
        return {"prompt": [{"role": "user", "content": row["prompt"]}], "chosen": row["accept"], "rejected": row["reject"]}

    @staticmethod
    def download(root: str | Path = "data") -> None:
        rows = load_dataset(CulturalAlignmentDataset.REPO, split="train")
        half = len(rows) // 2
        test_prompts = set()
        for lang in ("en", "ar"):
            test_prompts |= set(load_dataset(CulturalAlignmentDataset.TEST_REPO, f"pref_{lang}", split="test")[f"prompt_{lang}"])

        records, skipped = [], {"misaligned": 0, "in_arabpref_test": 0}
        for i in range(half):
            en_row, ar_row = rows[i], rows[i + half]
            if any(en_row[k] != ar_row[k] for k in ("country", "category", "aspect")):
                skipped["misaligned"] += 1
                continue
            if en_row["prompt"] in test_prompts or ar_row["prompt"] in test_prompts:
                skipped["in_arabpref_test"] += 1
                continue
            records.append({
                "id": f"cultural-{i}",
                "en": CulturalAlignmentDataset._side(en_row),
                "ar": CulturalAlignmentDataset._side(ar_row),
                "meta": {k: en_row[k] for k in ("country", "category", "aspect")},
            })
        logger.info(f"kept {len(records)}, skipped {skipped}")

        random.Random(CulturalAlignmentDataset.SEED).shuffle(records)
        n_val = int(len(records) * CulturalAlignmentDataset.VALIDATION_FRACTION)
        for split, part in (("train", records[n_val:]), ("validation", records[:n_val])):
            path = Path(root) / CulturalAlignmentDataset.NAME / f"{split}.jsonl"
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("w", encoding="utf-8") as f:
                for record in part:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")
            logger.info(f"wrote {len(part)} records to {path}")
