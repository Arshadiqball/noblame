"""A line is kept only when a prompt hash covers it."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['blameline']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import blameline

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, line):
    table = {}
    blameline.record(table, "lease.py", 1, 3, "abc", "run-1")
    row = blameline.blame(table, "lease.py", line)
    if row is None:
        return _refuse("no blame")
    return _keep(directory, row["run_id"])
