"""Collection utility functions."""

from typing import List, Dict, Any, Callable


def group_by(items: List[Any], key_func: Callable) -> Dict[Any, List[Any]]:
    """Group items by key function."""
    grouped = {}
    for item in items:
        key = key_func(item)
        if key not in grouped:
            grouped[key] = []
        grouped[key].append(item)
    return grouped


def flatten(nested_list: List[List[Any]]) -> List[Any]:
    """Flatten nested list."""
    return [item for sublist in nested_list for item in sublist]


def unique(items: List[Any]) -> List[Any]:
    """Get unique items preserving order."""
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

