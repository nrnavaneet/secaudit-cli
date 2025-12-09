"""Markdown report generator."""

from typing import Optional
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class MarkdownReporter(BaseReporter):
    """Generates Markdown reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate Markdown report."""
        md = f"""# Security Audit Report

**Target:** {result.target}

## Summary

- Total Findings: {len(result.findings)}
- Critical: {result.get_critical_count()}
- High: {result.get_high_count()}
- Medium: {result.get_medium_count()}
- Low: {result.get_low_count()}

## Findings

"""
        for finding in result.findings:
            md += f"""### {finding.title}

- **Severity:** {finding.severity.value}
- **Description:** {finding.description}
- **Location:** {finding.location}
- **Scanner:** {finding.scanner_name}

"""
        
        if output_path:
            with open(output_path, 'w') as f:
                f.write(md)
            logger.info(f"Report written to {output_path}")
        
        return md
    
    def get_format_name(self) -> str:
        return "markdown"

