"""Infrastructure as Code scanner."""

import os
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class IACScanner(Scanner):
    """Scans Infrastructure as Code files (Terraform, CloudFormation, etc.)."""
    
    def __init__(self):
        super().__init__("iac_scanner")
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for IaC security issues."""
        findings = []
        
        iac_files = ['.tf', '.tfvars', '.json']  # Terraform, CloudFormation
        
        if os.path.isfile(target):
            if any(target.endswith(ext) for ext in iac_files):
                findings.extend(self._scan_iac_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if any(file.endswith(ext) for ext in iac_files):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_iac_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_iac_file(self, file_path: str) -> List[Finding]:
        """Scan an IaC file."""
        findings = []
        
        # TODO: Implement Terraform/CloudFormation parsing
        logger.debug(f"Scanning IaC file: {file_path}")
        
        return findings

