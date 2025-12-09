"""Configuration scanner for security misconfigurations."""

import os
import json
import yaml
from typing import List, Dict
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ConfigScanner(Scanner):
    """Scans configuration files for security issues."""
    
    def __init__(self):
        super().__init__("config_scanner")
        self.config_checks = {
            "debug_enabled": {
                "pattern": r"debug\s*[:=]\s*true",
                "severity": Severity.MEDIUM,
                "description": "Debug mode enabled in production"
            },
            "weak_crypto": {
                "pattern": r"(md5|sha1|des)\s*[:=]",
                "severity": Severity.HIGH,
                "description": "Weak cryptographic algorithm detected"
            },
            "no_https": {
                "pattern": r"https\s*[:=]\s*false",
                "severity": Severity.HIGH,
                "description": "HTTPS disabled"
            },
        }
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for configuration issues."""
        findings = []
        
        config_files = ['.env', 'config.json', 'config.yaml', 'config.yml', 
                       'settings.json', 'application.properties']
        
        if os.path.isfile(target):
            if os.path.basename(target) in config_files or target.endswith(('.json', '.yaml', '.yml', '.properties')):
                findings.extend(self._scan_config_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file in config_files or file.endswith(('.json', '.yaml', '.yml', '.properties')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_config_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_config_file(self, file_path: str) -> List[Finding]:
        """Scan a configuration file."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.split('\n')
                
                for check_name, check_config in self.config_checks.items():
                    pattern = check_config["pattern"]
                    for line_num, line in enumerate(lines, 1):
                        import re
                        if re.search(pattern, line, re.IGNORECASE):
                            finding = Finding(
                                finding_id=f"{check_name}_{file_path}_{line_num}",
                                title=check_config["description"],
                                severity=check_config["severity"],
                                scanner_name=self.name,
                                description=f"Configuration issue: {check_name}"
                            )
                            finding.set_location(file_path, line_num)
                            findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning config file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

