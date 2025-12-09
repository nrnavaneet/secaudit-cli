"""Path utility functions."""

import os
from pathlib import Path
from typing import List


def normalize_path(path: str) -> str:
    """Normalize a file path."""
    return str(Path(path).resolve())


def is_subpath(child: str, parent: str) -> bool:
    """Check if child path is under parent path."""
    try:
        parent_path = Path(parent).resolve()
        child_path = Path(child).resolve()
        return parent_path in child_path.parents or parent_path == child_path
    except Exception:
        return False


def get_relative_path(file_path: str, base_path: str) -> str:
    """Get relative path from base."""
    try:
        return os.path.relpath(file_path, base_path)
    except Exception:
        return file_path

