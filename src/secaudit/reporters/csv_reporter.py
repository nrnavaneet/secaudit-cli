"""CSV report generator."""

import csv
from typing import Optional
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class CsvReporter(BaseReporter):
    """Generates CSV reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate CSV report."""
        rows = []
        for finding in result.findings:
            rows.append({
                'Title': finding.title,
                'Severity': finding.severity.value,
                'Description': finding.description,
                'Location': str(finding.location) if finding.location else '',
                'Scanner': finding.scanner_name,
            })
        
        if output_path:
            with open(output_path, 'w', newline='') as f:
                if rows:
                    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                    writer.writeheader()
                    writer.writerows(rows)
            logger.info(f"Report written to {output_path}")
        
        return str(rows)
    
    def get_format_name(self) -> str:
        return "csv"

