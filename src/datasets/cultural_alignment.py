# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "so do 3 and add docs/dataset.md with very small
# paragrpah on this ... and also run download of cultulral_alignment"
"""ArabPref training set: culture-aware preference pairs, parallel English / MSA Arabic. Training data.

* Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo, split train (31,060 rows)
  https://huggingface.co/datasets/Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo

The file holds 15,530 English rows followed by the 15,530 Arabic translations in the
same order, so row i pairs with row i + 15,530 (checked: same country/category/aspect).
Pairs whose prompt also appears in the ArabPref test set are dropped (leakage).
Cleaning (see docs/dataset.md): strip leftover "Prompt:/Accept:/Reject:" labels; drop pairs whose
Arabic/English length ratio is an outlier (the Arabic "prompt" is often an answer, not a translation)
or that contain an AI refusal; drop duplicate English or Arabic prompts before the split.
Writes train (95%) and validation (5%, fixed seed).

Each record on disk (data/cultural_alignment/<split>.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta": {...}}
"""

import json
import random
import re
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
    # Thresholds from reviewing 50 length outliers (docs/dataset.md). Ratios are len(ar) / len(en), diacritics removed.
    PROMPT_RATIO = (0.5, 1.5)  # outside this, the Arabic "prompt" was an answer (40/40 checked)
    ANSWER_MIN_RATIO = 0.4     # chosen/rejected collapsed to just the quoted phrase
    # EN "how should I greet/thank X?" whose AR "prompt" is the greeting itself (38/38 checked)
    AR_GREETING = re.compile(r"^\W*(السلام عليكم|مرحب|أهلا|اهلا|عفو|عذر|معذرة|شكر|يسعدني|تشرف|صباح الخير|مساء الخير)")
    EN_GREETING = re.compile(r"^\W*(hello|hi|hey|salam|assalam|marhaba|ahlan|thank|excuse|good morning|good evening)", re.IGNORECASE)
    DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0640]")
    LABEL = re.compile(r"^\s*(prompt|accept|reject)\s*:\s*", re.IGNORECASE)
    REFUSAL = re.compile(r"as an ai|language model|نموذج لغ|كنموذج ذكاء", re.IGNORECASE)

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
        clean = lambda text: CulturalAlignmentDataset.LABEL.sub("", text).strip()
        return {"prompt": [{"role": "user", "content": clean(row["prompt"])}],
                "chosen": clean(row["accept"]), "rejected": clean(row["reject"])}

    @staticmethod
    def _problem(en: dict, ar: dict) -> str | None:
        """Return why a cleaned pair should be dropped, or None to keep it."""
        texts = lambda side: (side["prompt"][0]["content"], side["chosen"], side["rejected"])
        (en_p, en_c, en_r), (ar_p, ar_c, ar_r) = texts(en), texts(ar)
        if "?" in en_p and not re.search("[?؟]", ar_p):  # an English question became an Arabic statement (30/30 broken)
            return "question_lost"
        bare_ar_p = CulturalAlignmentDataset.DIACRITICS.sub("", ar_p)
        if CulturalAlignmentDataset.AR_GREETING.match(bare_ar_p) and not CulturalAlignmentDataset.EN_GREETING.match(en_p):
            return "greeting_answer"
        if "[" in ar_p and "[" not in en_p:  # an answer template with a [name] placeholder
            return "greeting_answer"
        ratio = lambda a, e: len(CulturalAlignmentDataset.DIACRITICS.sub("", a)) / max(1, len(e))
        low, high = CulturalAlignmentDataset.PROMPT_RATIO
        if not low <= ratio(ar_p, en_p) <= high:
            return "prompt_ratio"
        if min(ratio(ar_c, en_c), ratio(ar_r, en_r)) < CulturalAlignmentDataset.ANSWER_MIN_RATIO:
            return "answer_ratio"
        if any(CulturalAlignmentDataset.REFUSAL.search(t) for t in texts(en) + texts(ar)):
            return "refusal"
        if en_c == en_r or ar_c == ar_r:
            return "chosen_equals_rejected"
        return None

    @staticmethod
    def download(root: str | Path = "data") -> None:
        rows = load_dataset(CulturalAlignmentDataset.REPO, split="train")
        half = len(rows) // 2
        test_prompts = set()
        for lang in ("en", "ar"):
            test_prompts |= set(load_dataset(CulturalAlignmentDataset.TEST_REPO, f"pref_{lang}", split="test")[f"prompt_{lang}"])

        records, seen = [], set()
        skipped = {"misaligned": 0, "in_arabpref_test": 0, "question_lost": 0, "greeting_answer": 0, "prompt_ratio": 0, "answer_ratio": 0,
                   "refusal": 0, "chosen_equals_rejected": 0, "duplicate": 0}
        for i in range(half):
            en_row, ar_row = rows[i], rows[i + half]
            if any(en_row[k] != ar_row[k] for k in ("country", "category", "aspect")):
                skipped["misaligned"] += 1
                continue
            if en_row["prompt"] in test_prompts or ar_row["prompt"] in test_prompts:
                skipped["in_arabpref_test"] += 1
                continue
            en, ar = CulturalAlignmentDataset._side(en_row), CulturalAlignmentDataset._side(ar_row)
            problem = CulturalAlignmentDataset._problem(en, ar)
            if problem:
                skipped[problem] += 1
                continue
            keys = {("en", en["prompt"][0]["content"]), ("ar", ar["prompt"][0]["content"])}
            if keys & seen:  # dedupe before the split, so no prompt is in both train and validation
                skipped["duplicate"] += 1
                continue
            seen |= keys
            records.append({
                "id": f"cultural-{i}",
                "en": en,
                "ar": ar,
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
