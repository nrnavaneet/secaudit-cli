"""Hash utility functions."""

import hashlib
from typing import Optional


def calculate_md5(data: bytes) -> str:
    """Calculate MD5 hash."""
    return hashlib.md5(data).hexdigest()


def calculate_sha256(data: bytes) -> str:
    """Calculate SHA256 hash."""
    return hashlib.sha256(data).hexdigest()


def calculate_file_hash(file_path: str, algorithm: str = "sha256") -> Optional[str]:
    """Calculate hash of file."""
    try:
        hash_obj = hashlib.new(algorithm)
        with open(file_path, 'rb') as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_obj.update(chunk)
        return hash_obj.hexdigest()
    except Exception:
        return None

