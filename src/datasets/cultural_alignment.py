# Renames and utils.py by Claude Opus 5.5 (claude-opus-5-5). User prompt: "rename functions name _promelm _side move
# _write to dataset/utils.py do it in all datasets ... make it like actions convert_row_to_* ... option A and rebane"
# CulturalAlignmentFilter split out by Claude Opus 5.5 (claude-opus-5-5). User prompt: "add function for text filter
# instead of making it inside CulturalAlignmentDataset ... make it another class under it ... (A) and rename files
# so train_processed be train and train be raw_train"
# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "so do 3 and add docs/dataset.md with very small
# paragrpah on this ... and also run download of cultulral_alignment"
# process() rewritten by Claude Opus 5.5 (claude-opus-5-5). User prompt: "in cultural join WTH is that code clean it
# WTH is NamedTemporaryFile and why use it just drop it in data move imports to be global make the function smaller"
"""ArabPref training set: culture-aware preference pairs, parallel English / MSA Arabic. Training data.

* Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo, split train (31,060 rows)
  https://huggingface.co/datasets/Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo

The file holds 15,530 English rows followed by the 15,530 Arabic translations in the
same order, so row i pairs with row i + 15,530 (checked: same country/category/aspect).
Pairs whose prompt also appears in the ArabPref test set are dropped (leakage).
Cleaning (see docs/dataset.md): strip leftover "Prompt:/Accept:/Reject:" labels; drop pairs whose
Arabic/English length ratio is an outlier (the Arabic "prompt" is often an answer, not a translation)
or that contain an AI refusal; drop duplicate English or Arabic prompts before the split.
download() writes raw_train (95%) and raw_validation (5%, fixed seed), already rule-filtered.
CulturalAlignmentFilter.filter_by_embedding_model() then drops pairs whose EN/AR sides are not translations
of each other (min LaBSE cosine over prompt/chosen/rejected) and writes train / validation, which the dataset loads.

Each record on disk (data/cultural_alignment/{raw_,}<split>.jsonl):
    {"id", "en": {"prompt", "chosen", "rejected"}, "ar": {...}, "meta": {...}}
"""

import re
import random
from pathlib import Path
from loguru import logger

import torch
from datasets import load_dataset
from sentence_transformers import SentenceTransformer
from torch.utils.data import Dataset

from .utils import load_records_for_mode, read_jsonl, write_jsonl


class CulturalAlignmentDataset(Dataset):
    NAME = "cultural_alignment"
    SPLITS = ("train", "validation")
    REPO = "Skywalker-Harrison-mbz/cultural_alignment_ar_en_dpo"
    TEST_REPO = "Skywalker-Harrison-mbz/ArabPref"
    LABEL = re.compile(r"^\s*(prompt|accept|reject)\s*:\s*", re.IGNORECASE)

    def __init__(self, root: str | Path = "data", split: str = "train", mode: str = "parallel"):
        path = Path(root) / self.NAME / f"{split}.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"{path} not found, run CulturalAlignmentDataset.download() "
                                    "then CulturalAlignmentFilter.filter_by_embedding_model() first")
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
    def _convert_row_to_preference(row: dict) -> dict:
        clean = lambda text: CulturalAlignmentDataset.LABEL.sub("", text).strip()
        return {"prompt": [{"role": "user", "content": clean(row["prompt"])}],
                "chosen": clean(row["accept"]), "rejected": clean(row["reject"])}

    @staticmethod
    def download(root: str | Path = "data", validation_fraction: float = 0.05, seed: int = 0,
                 text_filter: "CulturalAlignmentFilter | None" = None) -> None:
        text_filter = text_filter or CulturalAlignmentFilter()
        rows = load_dataset(CulturalAlignmentDataset.REPO, split="train")
        half = len(rows) // 2
        test_prompts = set()
        for lang in ("en", "ar"):
            test_prompts |= set(load_dataset(CulturalAlignmentDataset.TEST_REPO, f"pref_{lang}", split="test")[f"prompt_{lang}"])

        records, seen = [], set()
        skipped = {"misaligned": 0, "in_arabpref_test": 0, "bad_translation": 0, "duplicate": 0}
        for i in range(half):
            en_row, ar_row = rows[i], rows[i + half]
            if any(en_row[k] != ar_row[k] for k in ("country", "category", "aspect")):
                skipped["misaligned"] += 1
                continue
            if en_row["prompt"] in test_prompts or ar_row["prompt"] in test_prompts:
                skipped["in_arabpref_test"] += 1
                continue
            en = CulturalAlignmentDataset._convert_row_to_preference(en_row)
            ar = CulturalAlignmentDataset._convert_row_to_preference(ar_row)
            if text_filter.is_bad_translation(en, ar):
                skipped["bad_translation"] += 1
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

        random.Random(seed).shuffle(records)
        n_val = int(len(records) * validation_fraction)
        for split, part in (("train", records[n_val:]), ("validation", records[:n_val])):
            write_jsonl(Path(root) / CulturalAlignmentDataset.NAME / f"raw_{split}.jsonl", part)


class CulturalAlignmentFilter:
    """Checks that the Arabic side of a cultural_alignment pair is a real translation of the English side."""
    # EN "how should I greet/thank X?" whose AR "prompt" is the greeting itself (38/38 checked)
    AR_GREETING = re.compile(r"^\W*(السلام عليكم|مرحب|أهلا|اهلا|عفو|عذر|معذرة|شكر|يسعدني|تشرف|صباح الخير|مساء الخير)")
    EN_GREETING = re.compile(r"^\W*(hello|hi|hey|salam|assalam|marhaba|ahlan|thank|excuse|good morning|good evening)", re.IGNORECASE)
    DIACRITICS = re.compile(r"[\u064B-\u0652\u0670\u0640]")
    REFUSAL = re.compile(r"as an ai|language model|نموذج لغ|كنموذج ذكاء", re.IGNORECASE)
    FIELDS = ("prompt", "chosen", "rejected")

    def __init__(self, prompt_ratio: tuple[float, float] = (0.5, 1.5), answer_min_ratio: float = 0.4,
                 model_name: str = "sentence-transformers/LaBSE", threshold: float = 0.5677,
                 device: str = "cuda", batch_size: int = 64):
        # Length thresholds from reviewing 50 outliers (docs/dataset.md). Ratios are len(ar) / len(en), diacritics removed.
        self.prompt_ratio = prompt_ratio          # outside this, the Arabic "prompt" was an answer (40/40 checked)
        self.answer_min_ratio = answer_min_ratio  # below this, chosen/rejected collapsed to just the quoted phrase
        self.model_name, self.threshold, self.device, self.batch_size = model_name, threshold, device, batch_size

    @staticmethod
    def _extract_texts(preference: dict) -> tuple[str, str, str]:
        return preference["prompt"][0]["content"], preference["chosen"], preference["rejected"]

    def _compute_length_ratio(self, ar_text: str, en_text: str) -> float:
        return len(self.DIACRITICS.sub("", ar_text)) / max(1, len(en_text))

    def has_lost_question(self, en: dict, ar: dict) -> bool:
        """An English question became an Arabic statement (30/30 checked were broken)."""
        en_prompt, ar_prompt = en["prompt"][0]["content"], ar["prompt"][0]["content"]
        return "?" in en_prompt and not re.search("[?؟]", ar_prompt)

    def has_greeting_as_prompt(self, en: dict, ar: dict) -> bool:
        """The Arabic "prompt" is a greeting or a [name] answer template, so it is an answer, not a question."""
        en_prompt, ar_prompt = en["prompt"][0]["content"], self.DIACRITICS.sub("", ar["prompt"][0]["content"])
        is_greeting = self.AR_GREETING.match(ar_prompt) and not self.EN_GREETING.match(en_prompt)
        return bool(is_greeting) or ("[" in ar_prompt and "[" not in en_prompt)

    def has_bad_length_ratio(self, en: dict, ar: dict) -> bool:
        (en_p, en_c, en_r), (ar_p, ar_c, ar_r) = self._extract_texts(en), self._extract_texts(ar)
        low, high = self.prompt_ratio
        if not low <= self._compute_length_ratio(ar_p, en_p) <= high:
            return True
        return min(self._compute_length_ratio(ar_c, en_c), self._compute_length_ratio(ar_r, en_r)) < self.answer_min_ratio

    def has_refusal(self, en: dict, ar: dict) -> bool:
        return any(self.REFUSAL.search(t) for t in self._extract_texts(en) + self._extract_texts(ar))

    @staticmethod
    def has_same_chosen_rejected(en: dict, ar: dict) -> bool:
        return en["chosen"] == en["rejected"] or ar["chosen"] == ar["rejected"]

    def is_bad_translation(self, en: dict, ar: dict) -> bool:
        checks = (self.has_lost_question, self.has_greeting_as_prompt, self.has_bad_length_ratio,
                  self.has_refusal, self.has_same_chosen_rejected)
        return any(check(en, ar) for check in checks)

    @staticmethod
    def _extract_field_texts(records: list[dict], lang: str, field: str) -> list[str]:
        texts = [r[lang][field] for r in records]
        return [t[0]["content"] for t in texts] if field == "prompt" else texts

    def filter_by_embedding_model(self, root: str | Path = "data") -> None:
        """Read raw_<split>.jsonl, keep pairs whose EN/AR cosine is > threshold for prompt, chosen and rejected,
        write <split>.jsonl."""
        model = SentenceTransformer(self.model_name, device=self.device)
        directory = Path(root) / CulturalAlignmentDataset.NAME
        for split in CulturalAlignmentDataset.SPLITS:
            records = read_jsonl(directory / f"raw_{split}.jsonl")
            score = torch.ones(len(records))
            for field in self.FIELDS:
                en, ar = (model.encode(self._extract_field_texts(records, lang, field), batch_size=self.batch_size,
                                       normalize_embeddings=True, convert_to_tensor=True, show_progress_bar=True)
                          for lang in ("en", "ar"))
                score = torch.minimum(score, (en * ar).sum(-1).cpu())
            write_jsonl(directory / f"{split}.jsonl", [r for r, s in zip(records, score) if s > self.threshold])
