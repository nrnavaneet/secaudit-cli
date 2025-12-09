"""JSON report generator."""

import json
from typing import Optional
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class JsonReporter(BaseReporter):
    """Generates JSON reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate JSON report."""
        report = {
            'target': result.target,
            'summary': result.get_summary(),
            'findings': [f.to_dict() for f in result.findings],
            'errors': result.errors,
        }
        
        json_str = json.dumps(report, indent=2)
        
        if output_path:
            with open(output_path, 'w') as f:
                f.write(json_str)
            logger.info(f"Report written to {output_path}")
        
        return json_str
    
    def get_format_name(self) -> str:
        return "json"

