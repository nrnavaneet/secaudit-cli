"""Scan history command."""

import json
from pathlib import Path
from typing import List


def get_scan_history(history_dir: str) -> List[dict]:
    """Get scan history."""
    history = []
    history_path = Path(history_dir)
    if history_path.exists():
        for file in history_path.glob("*.json"):
            try:
                with open(file, 'r') as f:
                    history.append(json.load(f))
            except Exception:
                pass
    return history

