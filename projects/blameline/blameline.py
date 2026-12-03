"""blameline — blame a line back to a prompt hash."""
from __future__ import annotations


def record(table: dict, path: str, start: int, end: int, prompt_hash: str, run_id: str) -> None:
    if end < start or start < 1:
        raise ValueError("invalid line range")
    if not path.strip() or not prompt_hash.strip() or not run_id.strip():
        raise ValueError("path, prompt_hash, and run_id required")
    table.setdefault(path, []).append(
        {"start": start, "end": end, "prompt_hash": prompt_hash, "run_id": run_id}
    )


def blame(table: dict, path: str, line: int) -> dict | None:
    matches = [row for row in table.get(path, []) if row["start"] <= line <= row["end"]]
    return None if not matches else matches[-1]
