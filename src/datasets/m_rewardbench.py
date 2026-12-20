"""M-RewardBench (Arabic) paired with the original English RewardBench.

* Arabic: CohereLabsCommunity/multilingual-reward-bench, config arb_Arab
  https://huggingface.co/datasets/CohereLabsCommunity/multilingual-reward-bench
* English: allenai/reward-bench, split filtered
  https://huggingface.co/datasets/allenai/reward-bench

M-RewardBench is a translation of RewardBench and keeps the RewardBench id,
so the two are joined on id. Test split only: use it for evaluation.

Each record on disk (data/m_rewardbench/test.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"} | None, "ar": {...}, "meta": {...}}
"""

import json
from pathlib import Path

from datasets import load_dataset
from loguru import logger
from torch.utils.data import Dataset


class MRewardBenchDataset(Dataset):
    """Parallel English-Arabic RewardBench preference pairs (about 2.87k).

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

        with path.open(encoding="utf-8") as f:
            records = [json.loads(line) for line in f if line.strip()]
        if mode == "parallel":
            records = [r for r in records if r["en"] is not None and r["ar"] is not None]
        else:
            records = [r for r in records if r[mode] is not None]

        self.mode = mode
        self.records = records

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

        path = Path(root) / MRewardBenchDataset.NAME / "test.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        n_missing_en = 0
        with path.open("w", encoding="utf-8") as f:
            for row in arabic:
                en_row = english_by_id.get((int(row["id"]), row["source"]))
                n_missing_en += en_row is None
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
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        logger.info(f"wrote {len(arabic)} records to {path} ({n_missing_en} without an English side)")
