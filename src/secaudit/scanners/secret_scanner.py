"""Secret scanner for detecting hardcoded credentials."""

import os
import re
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.models.location import Location
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class SecretScanner(Scanner):
    """Scans for hardcoded secrets, API keys, and credentials."""
    
    def __init__(self):
        super().__init__("secret_scanner")
        self.secret_patterns = {
            "api_key": [
                r"api[_-]?key\s*[:=]\s*['\"]([^'\"]{20,})['\"]",
                r"apikey\s*[:=]\s*['\"]([^'\"]{20,})['\"]",
            ],
            "password": [
                r"password\s*[:=]\s*['\"]([^'\"]{8,})['\"]",
                r"pwd\s*[:=]\s*['\"]([^'\"]{8,})['\"]",
            ],
            "token": [
                r"token\s*[:=]\s*['\"]([^'\"]{20,})['\"]",
                r"bearer\s+([A-Za-z0-9\-_]{20,})",
            ],
            "aws_key": [
                r"AKIA[0-9A-Z]{16}",
                r"aws[_-]?access[_-]?key[_-]?id\s*[:=]\s*['\"]([^'\"]+)['\"]",
            ],
        }
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for secrets."""
        findings = []
        
        if os.path.isfile(target):
            findings.extend(self._scan_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if not file.endswith(('.pyc', '.pyo', '.log')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_file(self, file_path: str) -> List[Finding]:
        """Scan a single file for secrets."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                for secret_type, patterns in self.secret_patterns.items():
                    for pattern in patterns:
                        for line_num, line in enumerate(lines, 1):
                            matches = re.finditer(pattern, line, re.IGNORECASE)
                            for match in matches:
                                finding = Finding(
                                    finding_id=f"{secret_type}_{file_path}_{line_num}",
                                    title=f"Potential {secret_type.replace('_', ' ').title()} detected",
                                    severity=Severity.CRITICAL,
                                    scanner_name=self.name,
                                    description=f"Found potential {secret_type} in code"
                                )
                                finding.set_location(file_path, line_num)
                                finding.evidence = match.group(0)[:50] + "..."
                                findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

