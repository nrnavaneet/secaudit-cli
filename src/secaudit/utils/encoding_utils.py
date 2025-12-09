"""Encoding utility functions."""

import base64
from typing import Optional


def encode_base64(data: bytes) -> str:
    """Encode data to base64."""
    return base64.b64encode(data).decode('utf-8')


def decode_base64(data: str) -> Optional[bytes]:
    """Decode base64 data."""
    try:
        return base64.b64decode(data)
    except Exception:
        return None


def is_base64(text: str) -> bool:
    """Check if string is base64 encoded."""
    try:
        decode_base64(text)
        return True
    except Exception:
        return False

