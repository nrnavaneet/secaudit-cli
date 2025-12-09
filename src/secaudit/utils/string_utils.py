"""String utility functions."""

import re
from typing import List


def sanitize_string(text: str, max_length: int = 100) -> str:
    """Sanitize string for safe display."""
    if len(text) > max_length:
        return text[:max_length] + "..."
    return text


def extract_secrets(text: str) -> List[str]:
    """Extract potential secrets from text."""
    patterns = [
        r'[A-Za-z0-9+/]{40,}',  # Base64-like
        r'[A-Za-z0-9\-_]{32,}',  # Token-like
    ]
    secrets = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        secrets.extend(matches)
    return secrets


def mask_secret(secret: str, visible_chars: int = 4) -> str:
    """Mask a secret, showing only first few characters."""
    if len(secret) <= visible_chars:
        return "*" * len(secret)
    return secret[:visible_chars] + "*" * (len(secret) - visible_chars)

