"""File utility functions."""

import os
from pathlib import Path
from typing import List, Optional


def get_file_size(file_path: str) -> int:
    """Get file size in bytes."""
    return os.path.getsize(file_path)


def is_binary_file(file_path: str) -> bool:
    """Check if file is binary."""
    try:
        with open(file_path, 'rb') as f:
            chunk = f.read(1024)
            return b'\0' in chunk
    except Exception:
        return True


def get_file_extension(file_path: str) -> str:
    """Get file extension."""
    return Path(file_path).suffix


def list_files(directory: str, extensions: Optional[List[str]] = None) -> List[str]:
    """List files in directory, optionally filtered by extension."""
    files = []
    for root, dirs, filenames in os.walk(directory):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            if extensions:
                if any(file_path.endswith(ext) for ext in extensions):
                    files.append(file_path)
            else:
                files.append(file_path)
    return files


def read_file_safely(file_path: str, max_size: int = 10 * 1024 * 1024) -> Optional[str]:
    """Read file safely with size limit."""
    try:
        if get_file_size(file_path) > max_size:
            return None
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception:
        return None

