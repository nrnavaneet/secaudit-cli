"""Statistics command."""

from secaudit.models.scan_result import ScanResult


def get_statistics(result: ScanResult) -> dict:
    """Get statistics from scan result."""
    return result.get_summary()

