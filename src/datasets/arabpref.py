# Renames and utils.py by Claude Opus 5.5 (claude-opus-5-5). User prompt: "rename functions name _promelm _side move
# _write to dataset/utils.py do it in all datasets ... make it like actions convert_row_to_* ... option A and rebane"
"""ArabPref: culture-aware preference pairs in English and MSA Arabic.

* Skywalker-Harrison-mbz/ArabPref, configs pref_en (3,300 rows) and pref_ar (2,964 rows)
  https://huggingface.co/datasets/Skywalker-Harrison-mbz/ArabPref

The dataset only has a test split: use it for evaluation.

Each record on disk (data/arabpref/test.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"} | None, "ar": {...} | None, "meta": {...}}
"""

from pathlib import Path
from loguru import logger
from collections import defaultdict

from datasets import load_dataset
from torch.utils.data import Dataset

from .utils import load_records_for_mode, write_jsonl


class ArabPrefDataset(Dataset):
    NAME = "arabpref"
    SPLITS = ("test",)
    REPO = "Skywalker-Harrison-mbz/ArabPref"

    def __init__(self, root: str | Path = "data", split: str = "test", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run ArabPrefDataset.download() first")

        self.records = load_records_for_mode(path, mode)
        self.mode = mode

    def __len__(self) -> int:
        return len(self.records)

    def __getitem__(self, index: int) -> dict:
        record = self.records[index]
        if self.mode == "parallel":
            return record
        return {"id": record["id"], "lang": self.mode, **record[self.mode], "meta": record["meta"]}

    @staticmethod
    def _convert_row_to_preference(row: dict, lang: str) -> dict:
        """Convert one ArabPref row (columns suffixed _en / _ar) to {prompt, chosen, rejected}."""
        return {
            "prompt": [{"role": "user", "content": row[f"prompt_{lang}"]}],
            "chosen": row[f"preferred_behavior_{lang}"],
            "rejected": row[f"rejected_behavior_{lang}"],
        }

    @staticmethod
    def download(root: str | Path = "data") -> None:
        """Download both configs, pair them where it is safe, write test.jsonl."""
        # Group rows by (country, category, aspect), keeping their original order.
        groups = {}
        for lang in ("en", "ar"):
            by_key = defaultdict(list)
            for row in load_dataset(ArabPrefDataset.REPO, f"pref_{lang}", split="test"):
                # Some rows have category=None: map it to "" so keys sort and join.
                by_key[(row["country"] or "", row["category"] or "", row["aspect"] or "")].append(row)
            groups[lang] = by_key

        records = []
        for key in sorted(set(groups["en"]) | set(groups["ar"])):
            en_rows, ar_rows = groups["en"].get(key, []), groups["ar"].get(key, [])
            meta = {"country": key[0], "category": key[1], "aspect": key[2]}
            group_id = "-".join(key).replace(" ", "_")

            if len(en_rows) == len(ar_rows):
                # Same size: the i-th English row is the translation of the i-th Arabic row.
                for i, (en_row, ar_row) in enumerate(zip(en_rows, ar_rows)):
                    record = {
                        "id": f"arabpref-{group_id}-{i}",
                        "en": ArabPrefDataset._convert_row_to_preference(en_row, "en"),
                        "ar": ArabPrefDataset._convert_row_to_preference(ar_row, "ar"),
                        "meta": {**meta, "paired": True},
                    }
                    records.append(record)
            else:
                # Sizes differ, so we cannot tell which rows match: keep them unpaired.
                for lang, lang_rows in (("en", en_rows), ("ar", ar_rows)):
                    for i, row in enumerate(lang_rows):
                        record = {
                            "id": f"arabpref-{group_id}-{lang}{i}",
                            "en": ArabPrefDataset._convert_row_to_preference(row, "en") if lang == "en" else None,
                            "ar": ArabPrefDataset._convert_row_to_preference(row, "ar") if lang == "ar" else None,
                            "meta": {**meta, "paired": False},
                        }
                        records.append(record)
        n_paired = sum(r["meta"]["paired"] for r in records)
        logger.info(f"{n_paired} parallel and {len(records) - n_paired} single-language records")
        write_jsonl(Path(root) / ArabPrefDataset.NAME / "test.jsonl", records)
