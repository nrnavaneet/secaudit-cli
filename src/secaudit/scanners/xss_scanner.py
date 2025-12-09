"""XSS (Cross-Site Scripting) scanner."""

import os
import re
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class XSSScanner(Scanner):
    """Scans for XSS vulnerabilities."""
    
    def __init__(self):
        super().__init__("xss_scanner")
        self.xss_patterns = [
            r"innerHTML\s*=\s*.*\+",
            r"document\.write\s*\(",
            r"\.html\s*\(\s*[^)]*\+",
            r"eval\s*\(",
        ]
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for XSS patterns."""
        findings = []
        
        if os.path.isfile(target):
            if target.endswith(('.js', '.jsx', '.html', '.ts', '.tsx')):
                findings.extend(self._scan_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file.endswith(('.js', '.jsx', '.html', '.ts', '.tsx')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_file(self, file_path: str) -> List[Finding]:
        """Scan a file for XSS vulnerabilities."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                for pattern in self.xss_patterns:
                    for line_num, line in enumerate(lines, 1):
                        if re.search(pattern, line, re.IGNORECASE):
                            finding = Finding(
                                finding_id=f"xss_{file_path}_{line_num}",
                                title="Potential XSS vulnerability",
                                severity=Severity.HIGH,
                                scanner_name=self.name,
                                description="Unsafe DOM manipulation detected"
                            )
                            finding.set_location(file_path, line_num)
                            findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

