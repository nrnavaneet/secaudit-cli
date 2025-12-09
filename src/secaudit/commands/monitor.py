"""Continuous monitoring command."""

import time
from secaudit.core.engine import ScanEngine


def monitor(target: str, interval: int = 3600):
    """Continuously monitor target for changes."""
    engine = ScanEngine()
    while True:
        result = engine.scan(target)
        # TODO: Compare with previous results
        time.sleep(interval)

