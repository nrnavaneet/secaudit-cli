"""Regular expression utilities."""

import re
from typing import List, Pattern


def compile_patterns(patterns: List[str]) -> List[Pattern]:
    """Compile list of regex patterns."""
    return [re.compile(p, re.IGNORECASE) for p in patterns]


def find_all_matches(text: str, pattern: Pattern) -> List[re.Match]:
    """Find all matches of pattern in text."""
    return list(pattern.finditer(text))


def match_any(text: str, patterns: List[Pattern]) -> bool:
    """Check if text matches any pattern."""
    return any(p.search(text) for p in patterns)

