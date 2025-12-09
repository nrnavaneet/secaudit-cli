"""Baseline management command."""

import json
from secaudit.models.scan_result import ScanResult


def create_baseline(result: ScanResult, output_path: str):
    """Create baseline from scan result."""
    baseline = {
        'target': result.target,
        'findings': [f.finding_id for f in result.findings],
        'timestamp': result.start_time.isoformat()
    }
    with open(output_path, 'w') as f:
        json.dump(baseline, f, indent=2)

