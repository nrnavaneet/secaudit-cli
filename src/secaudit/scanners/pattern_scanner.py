"""Pattern-based scanner for custom rules."""

import os
import re
from typing import List, Dict
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.core.rule import SecurityRule
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class PatternScanner(Scanner):
    """Scans using custom pattern-based rules."""
    
    def __init__(self):
        super().__init__("pattern_scanner")
        self.rules: List[SecurityRule] = []
    
    def add_rule(self, rule: SecurityRule):
        """Add a custom rule."""
        self.rules.append(rule)
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target using pattern rules."""
        findings = []
        
        if os.path.isfile(target):
            findings.extend(self._scan_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    file_path = os.path.join(root, file)
                    findings.extend(self._scan_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_file(self, file_path: str) -> List[Finding]:
        """Scan a file using pattern rules."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
                for rule in self.rules:
                    if not rule.enabled:
                        continue
                    
                    for line_num, line in enumerate(lines, 1):
                        if rule.matches(line):
                            finding = Finding(
                                finding_id=f"pattern_{rule.rule_id}_{file_path}_{line_num}",
                                title=rule.name,
                                severity=rule.severity,
                                scanner_name=self.name,
                                description=rule.description
                            )
                            finding.set_location(file_path, line_num)
                            findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

