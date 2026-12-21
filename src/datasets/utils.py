# Written by Claude Opus 5.5 (claude-opus-5-5). User prompt: "rename functions name _promelm _side move _write to
# dataset/utils.py do it in all datasets"; read_jsonl added for the CulturalAlignmentFilter split;
# load_records_for_mode from "i fee like selected lines are all common betweel all datasets can you move it to utils"
"""Helpers shared by the datasets."""

import json
from pathlib import Path

from loguru import logger


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_records_for_mode(path: Path, mode: str) -> list[dict]:
    """Read records and keep those that have the needed side: both for "parallel", else only `mode` ("en"/"ar")."""
    records = read_jsonl(path)
    if mode == "parallel":
        return [r for r in records if r["en"] is not None and r["ar"] is not None]
    return [r for r in records if r[mode] is not None]


def write_jsonl(path: Path, records: list[dict]) -> None:
    """Write records to path, one JSON object per line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    logger.info(f"wrote {len(records)} records to {path}")
