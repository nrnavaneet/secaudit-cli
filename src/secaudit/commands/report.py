"""Report generation command."""

from secaudit.models.scan_result import ScanResult
from secaudit.reporters.json_reporter import JsonReporter
from secaudit.reporters.html_reporter import HtmlReporter


def generate_report(result: ScanResult, format: str, output: str):
    """Generate report in specified format."""
    reporters = {
        'json': JsonReporter(),
        'html': HtmlReporter(),
    }
    reporter = reporters.get(format, JsonReporter())
    return reporter.generate(result, output)

