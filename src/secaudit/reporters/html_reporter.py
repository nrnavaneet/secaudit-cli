"""HTML report generator."""

from typing import Optional
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class HtmlReporter(BaseReporter):
    """Generates HTML reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate HTML report."""
        html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Security Audit Report</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .finding {{ border: 1px solid #ccc; padding: 10px; margin: 10px 0; }}
        .critical {{ background-color: #ffebee; }}
        .high {{ background-color: #fff3e0; }}
        .medium {{ background-color: #fff9c4; }}
        .low {{ background-color: #e8f5e9; }}
    </style>
</head>
<body>
    <h1>Security Audit Report</h1>
    <h2>Target: {result.target}</h2>
    <p>Total Findings: {len(result.findings)}</p>
    <h3>Findings</h3>
"""
        for finding in result.findings:
            html += f"""
    <div class="finding {finding.severity.value}">
        <h4>{finding.title}</h4>
        <p><strong>Severity:</strong> {finding.severity.value}</p>
        <p><strong>Description:</strong> {finding.description}</p>
        <p><strong>Location:</strong> {finding.location}</p>
    </div>
"""
        html += """
</body>
</html>
"""
        
        if output_path:
            with open(output_path, 'w') as f:
                f.write(html)
            logger.info(f"Report written to {output_path}")
        
        return html
    
    def get_format_name(self) -> str:
        return "html"

