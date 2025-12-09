"""Threading utility functions."""

import threading
from typing import Callable, List, Any
from concurrent.futures import ThreadPoolExecutor


def run_parallel(func: Callable, items: List[Any], max_workers: int = 4) -> List[Any]:
    """Run function in parallel on items."""
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = list(executor.map(func, items))
    return results

