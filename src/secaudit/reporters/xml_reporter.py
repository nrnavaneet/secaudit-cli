"""XML report generator."""

import xml.etree.ElementTree as ET
from secaudit.reporters.base_reporter import BaseReporter
from secaudit.models.scan_result import ScanResult
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class XmlReporter(BaseReporter):
    """Generates XML reports."""
    
    def generate(self, result: ScanResult, output_path: str = None) -> str:
        """Generate XML report."""
        root = ET.Element("security_audit_report")
        root.set("target", result.target)
        
        summary = ET.SubElement(root, "summary")
        summary.set("total_findings", str(len(result.findings)))
        summary.set("critical", str(result.get_critical_count()))
        summary.set("high", str(result.get_high_count()))
        summary.set("medium", str(result.get_medium_count()))
        summary.set("low", str(result.get_low_count()))
        
        findings_elem = ET.SubElement(root, "findings")
        for finding in result.findings:
            finding_elem = ET.SubElement(findings_elem, "finding")
            finding_elem.set("title", finding.title)
            finding_elem.set("severity", finding.severity.value)
            finding_elem.set("scanner", finding.scanner_name)
            finding_elem.text = finding.description
        
        xml_str = ET.tostring(root, encoding='unicode')
        
        if output_path:
            tree = ET.ElementTree(root)
            tree.write(output_path, encoding='utf-8', xml_declaration=True)
            logger.info(f"Report written to {output_path}")
        
        return xml_str
    
    def get_format_name(self) -> str:
        return "xml"

