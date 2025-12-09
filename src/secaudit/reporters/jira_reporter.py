"""JIRA report generator."""

from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class JiraReporter(BaseReporter):
    """Generates JIRA-compatible reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate JIRA report."""
        # TODO: Implement JIRA format
        logger.warning("JIRA report generation not yet implemented")
        return ""
    
    def get_format_name(self) -> str:
        return "jira"

