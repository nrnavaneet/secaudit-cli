"""SARIF report generator."""

import json
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class SarifReporter(BaseReporter):
    """Generates SARIF (Static Analysis Results Interchange Format) reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate SARIF report."""
        sarif = {
            "version": "2.1.0",
            "$schema": "https://raw.githubusercontent.com/oasis-tcs/sarif-spec/master/Schemata/sarif-schema-2.1.0.json",
            "runs": [{
                "tool": {
                    "driver": {
                        "name": "Security Audit CLI",
                        "version": "1.0.0"
                    }
                },
                "results": [
                    {
                        "ruleId": f.finding_id,
                        "level": f.severity.value,
                        "message": {"text": f.description},
                        "locations": [{
                            "physicalLocation": {
                                "artifactLocation": {"uri": str(f.location) if f.location else ""}
                            }
                        }]
                    }
                    for f in result.findings
                ]
            }]
        }
        
        json_str = json.dumps(sarif, indent=2)
        
        if output_path:
            with open(output_path, 'w') as f:
                f.write(json_str)
            logger.info(f"Report written to {output_path}")
        
        return json_str
    
    def get_format_name(self) -> str:
        return "sarif"

