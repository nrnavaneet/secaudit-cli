"""Authentication and authorization scanner."""

import os
import re
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class AuthScanner(Scanner):
    """Scans for authentication and authorization issues."""
    
    def __init__(self):
        super().__init__("auth_scanner")
        self.auth_patterns = {
            "no_auth": [
                r"@app\.route\s*\([^)]*\)\s*\ndef\s+\w+\s*\(",
                r"def\s+\w+\s*\([^)]*\):\s*\n\s*return",
            ],
            "weak_auth": [
                r"password\s*==\s*['\"]",
                r"if\s+user\s*==\s*['\"]",
            ],
        }
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for authentication issues."""
        findings = []
        
        if os.path.isfile(target):
            findings.extend(self._scan_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file.endswith(('.py', '.js', '.java')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_file(self, file_path: str) -> List[Finding]:
        """Scan a file for authentication issues."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                for issue_type, patterns in self.auth_patterns.items():
                    for pattern in patterns:
                        if re.search(pattern, content, re.IGNORECASE | re.MULTILINE):
                            finding = Finding(
                                finding_id=f"auth_{issue_type}_{file_path}",
                                title=f"Authentication issue: {issue_type}",
                                severity=Severity.HIGH,
                                scanner_name=self.name,
                                description=f"Potential {issue_type.replace('_', ' ')} detected"
                            )
                            finding.set_location(file_path)
                            findings.append(finding)
                            break  # One finding per issue type per file
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

