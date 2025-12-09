"""Import command for results."""

import json
from secaudit.models.scan_result import ScanResult
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity


def import_results(file_path: str) -> ScanResult:
    """Import scan results from file."""
    with open(file_path, 'r') as f:
        data = json.load(f)
    
    result = ScanResult(data.get('target', ''))
    # TODO: Reconstruct findings from data
    return result

