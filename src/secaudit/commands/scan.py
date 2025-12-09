"""Scan command implementation."""

from secaudit.core.engine import ScanEngine
from secaudit.core.config import ScanConfig


def execute_scan(target: str, scanners: list = None, config: dict = None):
    """Execute security scan."""
    engine = ScanEngine()
    scan_config = ScanConfig() if not config else ScanConfig()
    return engine.scan(target, scanners, scan_config.config)

