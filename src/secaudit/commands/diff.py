"""Diff command for comparing scan results."""

from secaudit.models.scan_result import ScanResult


def compare_results(result1: ScanResult, result2: ScanResult) -> dict:
    """Compare two scan results."""
    diff = {
        'new_findings': [],
        'fixed_findings': [],
        'unchanged_findings': []
    }
    # TODO: Implement comparison logic
    return diff

