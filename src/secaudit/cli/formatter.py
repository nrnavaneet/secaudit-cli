"""CLI output formatting utilities."""

from secaudit.utils.color_utils import colorize


def format_finding(finding) -> str:
    """Format a finding for console output."""
    severity_colors = {
        'critical': 'red',
        'high': 'red',
        'medium': 'yellow',
        'low': 'green',
    }
    color = severity_colors.get(finding.severity.value, 'white')
    return f"[{colorize(finding.severity.value.upper(), color)}] {finding.title}"

