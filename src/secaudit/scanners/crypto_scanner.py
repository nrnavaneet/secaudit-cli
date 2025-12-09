"""Cryptography scanner for weak crypto usage."""

import os
import re
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class CryptoScanner(Scanner):
    """Scans for weak cryptographic algorithms and practices."""
    
    def __init__(self):
        super().__init__("crypto_scanner")
        self.weak_crypto = {
            "md5": Severity.HIGH,
            "sha1": Severity.MEDIUM,
            "des": Severity.HIGH,
            "rc4": Severity.HIGH,
        }
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for weak cryptography."""
        findings = []
        
        if os.path.isfile(target):
            findings.extend(self._scan_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file.endswith(('.py', '.js', '.java', '.go', '.rs')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_file(self, file_path: str) -> List[Finding]:
        """Scan a file for weak crypto."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                for algo, severity in self.weak_crypto.items():
                    pattern = rf"\b{algo}\b"
                    for line_num, line in enumerate(lines, 1):
                        if re.search(pattern, line, re.IGNORECASE):
                            finding = Finding(
                                finding_id=f"crypto_{algo}_{file_path}_{line_num}",
                                title=f"Weak cryptographic algorithm: {algo.upper()}",
                                severity=severity,
                                scanner_name=self.name,
                                description=f"Use of deprecated/weak algorithm {algo.upper()}"
                            )
                            finding.set_location(file_path, line_num)
                            findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

