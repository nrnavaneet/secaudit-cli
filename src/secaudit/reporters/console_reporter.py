"""Console report generator."""

from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.color_utils import colorize
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ConsoleReporter(BaseReporter):
    """Generates console output reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate console report."""
        output = []
        output.append(f"\n{'='*60}")
        output.append("Security Audit Report")
        output.append(f"{'='*60}")
        output.append(f"Target: {result.target}")
        output.append(f"Total Findings: {len(result.findings)}")
        output.append(f"  Critical: {result.get_critical_count()}")
        output.append(f"  High: {result.get_high_count()}")
        output.append(f"  Medium: {result.get_medium_count()}")
        output.append(f"  Low: {result.get_low_count()}")
        output.append(f"{'='*60}\n")
        
        for finding in result.findings:
            severity_color = {
                'critical': 'red',
                'high': 'red',
                'medium': 'yellow',
                'low': 'green',
            }.get(finding.severity.value, 'white')
            
            output.append(f"[{colorize(finding.severity.value.upper(), severity_color)}] {finding.title}")
            output.append(f"  Location: {finding.location}")
            output.append(f"  {finding.description}\n")
        
        report_str = "\n".join(output)
        print(report_str)
        return report_str
    
    def get_format_name(self) -> str:
        return "console"

