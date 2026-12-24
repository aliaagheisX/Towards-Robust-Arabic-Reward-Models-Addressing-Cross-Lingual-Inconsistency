# Renames and utils.py by Claude Opus 5.5 (claude-opus-5-5). User prompt: "rename functions name _promelm _side move
# _write to dataset/utils.py do it in all datasets ... make it like actions convert_row_to_* ... option A and rebane"
# drop_training_overlap by Claude Opus 5.5 (claude-opus-5-5). User prompt: "drop M-RewardBench samples from dataset"
# (pairs whose prompt is also in UltraFeedback, found by the overlap check)
"""M-RewardBench (Arabic) paired with the original English RewardBench.

* Arabic: CohereLabsCommunity/multilingual-reward-bench, config arb_Arab
  https://huggingface.co/datasets/CohereLabsCommunity/multilingual-reward-bench
* English: allenai/reward-bench, split filtered
  https://huggingface.co/datasets/allenai/reward-bench

M-RewardBench is a translation of RewardBench and keeps the RewardBench id,
so the two are joined on id. Test split only: use it for evaluation.
Pairs whose prompt is also a training prompt are dropped (25 Chat Hard / llmbar prompts come from UltraFeedback),
so download the training sets first.

Each record on disk (data/m_rewardbench/test.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"} | None, "ar": {...}, "meta": {...}}
"""

import re
from pathlib import Path

from datasets import load_dataset
from loguru import logger
from torch.utils.data import Dataset

from .utils import load_records_for_mode, read_jsonl, write_jsonl


class MRewardBenchDataset(Dataset):
    """Parallel English-Arabic RewardBench preference pairs (2,844 after dropping the training overlap).

    Args:
        root: Folder that holds the downloaded data.
        split: Only "test" exists.
        mode: "parallel" returns records with both languages;
              "en" or "ar" returns flat items for that language.
    """

    NAME = "m_rewardbench"
    SPLITS = ("test",)
    AR_REPO = "CohereLabsCommunity/multilingual-reward-bench"
    AR_CONFIG = "arb_Arab"
    EN_REPO = "allenai/reward-bench"
    EN_SPLIT = "filtered"

    def __init__(self, root: str | Path = "data", split: str = "test", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run MRewardBenchDataset.download() first")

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
    def download(root: str | Path = "data") -> None:
        """Download both sides from the Hugging Face Hub, join them on id, write test.jsonl."""
        arabic = load_dataset(MRewardBenchDataset.AR_REPO, MRewardBenchDataset.AR_CONFIG, split="test")
        english = load_dataset(MRewardBenchDataset.EN_REPO, split=MRewardBenchDataset.EN_SPLIT)
        # ids are not unique in reward-bench (3692 appears twice), so join on (id, subset)
        english_by_id = {(int(row["id"]), row["subset"]): row for row in english}

        records = []
        for row in arabic:
            en_row = english_by_id.get((int(row["id"]), row["source"]))
            record = {
                "id": f"mrb-{row['id']}",
                "en": None if en_row is None else {
                    "prompt": [{"role": "user", "content": en_row["prompt"]}],
                    "chosen": en_row["chosen"],
                    "rejected": en_row["rejected"],
                },
                "ar": {
                    "prompt": [{"role": "user", "content": row["prompt"]}],
                    "chosen": row["chosen"],
                    "rejected": row["rejected"],
                },
                "meta": {
                    "source": row["source"],      # RewardBench subset, e.g. alpacaeval-easy
                    "category": row["category"],  # Chat / Chat Hard / Safety / Reasoning
                    "chosen_model": row["chosen_model"],
                    "rejected_model": row["rejected_model"],
                },
            }
            records.append(record)
        logger.info(f"{sum(r['en'] is None for r in records)} records without an English side")
        records = MRewardBenchDataset.drop_training_overlap(records, root)
        write_jsonl(Path(root) / MRewardBenchDataset.NAME / "test.jsonl", records)

    @staticmethod
    def drop_training_overlap(records: list[dict], root: str | Path = "data") -> list[dict]:
        """Drop pairs whose EN or AR prompt (lowercased, punctuation removed) is a train/validation prompt."""
        norm = lambda chat: re.sub(r"\W+", " ", " ".join(m["content"] for m in chat).lower()).strip()
        seen = set()
        for name in ("ultrafeedback_arabic", "cultural_alignment"):
            for split in ("train", "validation"):
                path = Path(root) / name / f"{split}.jsonl"
                if not path.exists():
                    raise FileNotFoundError(f"{path} not found, download the training sets before m_rewardbench")
                seen |= {norm(r[lang]["prompt"]) for r in read_jsonl(path) for lang in ("en", "ar") if r[lang]}
        kept = [r for r in records if not any(r[lang] and norm(r[lang]["prompt"]) in seen for lang in ("en", "ar"))]
        logger.info(f"dropped {len(records) - len(kept)} pairs whose prompt is in the training data")
        return kept
