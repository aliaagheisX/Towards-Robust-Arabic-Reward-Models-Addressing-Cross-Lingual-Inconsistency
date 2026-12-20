"""Argilla DPO-mix-7k in Arabic, paired with the English original. Training data.

* Arabic: 2A2I/argilla-dpo-mix-7k-arabic, splits train / test
  https://huggingface.co/datasets/2A2I/argilla-dpo-mix-7k-arabic
* English: argilla/dpo-mix-7k, splits train / test
  https://huggingface.co/datasets/argilla/dpo-mix-7k

The Arabic set is a row-by-row translation, so rows are joined by position.
A row is kept only if both sides have the same source dataset and ratings,
which guards against misalignment. The Arabic chats are stored as JSON strings.
Chats can be multi-turn: the prompt is the whole history before the final reply.
Ties (equal ratings) and malformed chats are dropped.
Writes train (95%), validation (5%, fixed seed) and test splits.

Each record on disk (data/dpo_mix_arabic/<split>.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta": {...}}
"""

import json
import random
from pathlib import Path

from datasets import load_dataset
from loguru import logger
from torch.utils.data import Dataset

ROLES = {"مستخدم": "user", "مساعد": "assistant", "نظام": "system"}


class DPOMixArabicDataset(Dataset):
    """Parallel English-Arabic DPO-mix-7k preference pairs.

    Args:
        root: Folder that holds the downloaded data.
        split: "train", "validation" or "test".
        mode: "parallel" returns records with both languages;
              "en" or "ar" returns flat items for that language.
    """

    NAME = "dpo_mix_arabic"
    SPLITS = ("train", "validation", "test")
    AR_REPO = "2A2I/argilla-dpo-mix-7k-arabic"
    EN_REPO = "argilla/dpo-mix-7k"
    VALIDATION_FRACTION = 0.05
    SEED = 0

    def __init__(self, root: str | Path = "data", split: str = "train", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run DPOMixArabicDataset.download() first")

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
    def _side(chosen_chat: list | str, rejected_chat: list | str) -> dict:
        """Turn two full chats into {prompt, chosen, rejected}.

        The prompt is the history before the final assistant reply.
        Raises ValueError if a chat does not end with an assistant reply
        or the two histories differ.
        """
        chats = []
        for chat in (chosen_chat, rejected_chat):
            if isinstance(chat, str):  # the Arabic rows store the chat as a JSON string
                chat = json.loads(chat)
            # The Arabic rows translate the role names too: map them back.
            chat = [{"role": ROLES.get(m["role"], m["role"]), "content": m["content"]} for m in chat]
            if not chat or chat[-1]["role"] != "assistant":
                raise ValueError("chat must end with an assistant reply")
            chats.append(chat)
        if chats[0][:-1] != chats[1][:-1]:
            raise ValueError("chosen and rejected chats have different histories")
        return {"prompt": chats[0][:-1], "chosen": chats[0][-1]["content"], "rejected": chats[1][-1]["content"]}

    @staticmethod
    def _build(split: str) -> list[dict]:
        """Join one split of the Arabic and English sets and return the kept records."""
        arabic = load_dataset(DPOMixArabicDataset.AR_REPO, split=split)
        english = load_dataset(DPOMixArabicDataset.EN_REPO, split=split)
        if len(arabic) != len(english):
            logger.warning(f"{split}: row counts differ (ar={len(arabic)}, en={len(english)})")

        records = []
        skipped = {"misaligned": 0, "tie": 0, "malformed": 0}
        for index, (ar_row, en_row) in enumerate(zip(arabic, english)):
            if any(ar_row[k] != en_row[k] for k in ("dataset", "chosen_rating", "rejected_rating")):
                skipped["misaligned"] += 1
                continue
            if en_row["chosen_rating"] == en_row["rejected_rating"]:
                skipped["tie"] += 1
                continue
            try:
                en_side = DPOMixArabicDataset._side(en_row["chosen"], en_row["rejected"])
                ar_side = DPOMixArabicDataset._side(ar_row["chosen"], ar_row["rejected"])
            except (ValueError, KeyError, TypeError):
                skipped["malformed"] += 1
                continue
            records.append({
                "id": f"dpomix-{split}-{index}",
                "en": en_side,
                "ar": ar_side,
                "meta": {
                    "source": en_row["dataset"],
                    "chosen_rating": en_row["chosen_rating"],
                    "rejected_rating": en_row["rejected_rating"],
                },
            })
        logger.info(f"{split}: kept {len(records)}, skipped {skipped}")
        return records

    @staticmethod
    def _write(root: str | Path, split: str, records: list[dict]) -> None:
        """Write records to <root>/<NAME>/<split>.jsonl."""
        path = Path(root) / DPOMixArabicDataset.NAME / f"{split}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            for record in records:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        logger.info(f"wrote {len(records)} records to {path}")

    @staticmethod
    def download(root: str | Path = "data") -> None:
        """Download both sides, join and filter them, write train / validation / test."""
        train = DPOMixArabicDataset._build("train")
        random.Random(DPOMixArabicDataset.SEED).shuffle(train)
        n_val = int(len(train) * DPOMixArabicDataset.VALIDATION_FRACTION)

        DPOMixArabicDataset._write(root, "train", train[n_val:])
        DPOMixArabicDataset._write(root, "validation", train[:n_val])
        DPOMixArabicDataset._write(root, "test", DPOMixArabicDataset._build("test"))
