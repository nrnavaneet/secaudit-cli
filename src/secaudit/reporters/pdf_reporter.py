"""PDF report generator."""

from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class PdfReporter(BaseReporter):
    """Generates PDF reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate PDF report."""
        # TODO: Implement PDF generation
        logger.warning("PDF report generation not yet implemented")
        return ""
    
    def get_format_name(self) -> str:
        return "pdf"

