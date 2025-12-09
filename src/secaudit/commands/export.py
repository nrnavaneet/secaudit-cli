"""Export command for results."""

import json
from secaudit.models.scan_result import ScanResult


def export_results(result: ScanResult, format: str, output_path: str):
    """Export scan results."""
    if format == 'json':
        with open(output_path, 'w') as f:
            json.dump({
                'findings': [f.to_dict() for f in result.findings],
                'summary': result.get_summary()
            }, f, indent=2)

