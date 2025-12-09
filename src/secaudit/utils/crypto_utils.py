"""Cryptography utility functions."""

import hashlib
from typing import Optional


def generate_hash(data: str, algorithm: str = "sha256") -> str:
    """Generate hash of data."""
    hash_obj = hashlib.new(algorithm)
    hash_obj.update(data.encode('utf-8'))
    return hash_obj.hexdigest()


def verify_hash(data: str, hash_value: str, algorithm: str = "sha256") -> bool:
    """Verify hash of data."""
    return generate_hash(data, algorithm) == hash_value

