"""UltraFeedback (binarized) in Arabic, paired with the English original. Training data.

* Arabic: alielfilali01/ultrafeedback-arabic, splits train / test
  https://huggingface.co/datasets/alielfilali01/ultrafeedback-arabic
* English: HuggingFaceH4/ultrafeedback_binarized, splits train_prefs / test_prefs
  https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized

The Arabic set is a row-by-row translation of the English one and keeps its
prompt_id. Rows are joined by position and kept only if both sides have the
same prompt_id. Ties (score_chosen == score_rejected) and malformed chats are
dropped. Writes train (95%), validation (5%, fixed seed) and test splits.

Each record on disk (data/ultrafeedback_arabic/<split>.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta": {...}}
"""

import json
import random
from collections import Counter
from pathlib import Path

from datasets import load_dataset
from loguru import logger
from torch.utils.data import Dataset


class UltraFeedbackArabicDataset(Dataset):
    """Parallel English-Arabic UltraFeedback preference pairs.

    Args:
        root: Folder that holds the downloaded data.
        split: "train", "validation" or "test".
        mode: "parallel" returns records with both languages;
              "en" or "ar" returns flat items for that language.
    """

    NAME = "ultrafeedback_arabic"
    SPLITS = ("train", "validation", "test")
    AR_REPO = "alielfilali01/ultrafeedback-arabic"
    EN_REPO = "HuggingFaceH4/ultrafeedback_binarized"
    EN_SPLIT = {"train": "train_prefs", "test": "test_prefs"}  # Arabic split -> English split
    VALIDATION_FRACTION = 0.05
    SEED = 0

    def __init__(self, root: str | Path = "data", split: str = "train", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run UltraFeedbackArabicDataset.download() first")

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
            if isinstance(chat, str):  # some translated rows store the chat as a JSON string
                chat = json.loads(chat)
            chat = [{"role": m["role"], "content": m["content"]} for m in chat]
            if not chat or chat[-1]["role"] != "assistant":
                raise ValueError("chat must end with an assistant reply")
            chats.append(chat)
        if chats[0][:-1] != chats[1][:-1]:
            raise ValueError("chosen and rejected chats have different histories")
        return {"prompt": chats[0][:-1], "chosen": chats[0][-1]["content"], "rejected": chats[1][-1]["content"]}

    @staticmethod
    def _build(ar_split: str) -> list[dict]:
        """Join one Arabic split with its English split and return the kept records."""
        arabic = load_dataset(UltraFeedbackArabicDataset.AR_REPO, split=ar_split)
        english = load_dataset(UltraFeedbackArabicDataset.EN_REPO, split=UltraFeedbackArabicDataset.EN_SPLIT[ar_split])
        if len(arabic) != len(english):
            logger.warning(f"{ar_split}: row counts differ (ar={len(arabic)}, en={len(english)})")

        # A prompt_id that occurs twice cannot be aligned by position (the Arabic copies are mixed up): drop it.
        counts = Counter(english["prompt_id"])
        records = []
        skipped = {"id_mismatch": 0, "duplicate_id": 0, "tie": 0, "malformed": 0}
        for ar_row, en_row in zip(arabic, english):
            if counts[en_row["prompt_id"]] > 1:
                skipped["duplicate_id"] += 1
                continue
            if ar_row["prompt_id"] != en_row["prompt_id"]:
                skipped["id_mismatch"] += 1
                continue
            if en_row["score_chosen"] == en_row["score_rejected"]:
                skipped["tie"] += 1
                continue
            try:
                en_side = UltraFeedbackArabicDataset._side(en_row["chosen"], en_row["rejected"])
                ar_side = UltraFeedbackArabicDataset._side(ar_row["chosen"], ar_row["rejected"])
            except (ValueError, KeyError, TypeError):
                skipped["malformed"] += 1
                continue
            records.append({
                "id": f"uf-{ar_split}-{en_row['prompt_id'][:16]}",
                "en": en_side,
                "ar": ar_side,
                "meta": {
                    "prompt_id": en_row["prompt_id"],
                    "score_chosen": en_row["score_chosen"],
                    "score_rejected": en_row["score_rejected"],
                },
            })
        logger.info(f"{ar_split}: kept {len(records)}, skipped {skipped}")
        return records

    @staticmethod
    def _write(root: str | Path, split: str, records: list[dict]) -> None:
        """Write records to <root>/<NAME>/<split>.jsonl."""
        path = Path(root) / UltraFeedbackArabicDataset.NAME / f"{split}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as f:
            for record in records:
                f.write(json.dumps(record, ensure_ascii=False) + "\n")
        logger.info(f"wrote {len(records)} records to {path}")

    @staticmethod
    def download(root: str | Path = "data") -> None:
        """Download both sides, join and filter them, write train / validation / test."""
        train = UltraFeedbackArabicDataset._build("train")
        random.Random(UltraFeedbackArabicDataset.SEED).shuffle(train)
        n_val = int(len(train) * UltraFeedbackArabicDataset.VALIDATION_FRACTION)

        UltraFeedbackArabicDataset._write(root, "train", train[n_val:])
        UltraFeedbackArabicDataset._write(root, "validation", train[:n_val])
        UltraFeedbackArabicDataset._write(root, "test", UltraFeedbackArabicDataset._build("test"))
