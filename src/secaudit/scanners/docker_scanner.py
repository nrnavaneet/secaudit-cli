"""Docker scanner for container security issues."""

import os
import re
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class DockerScanner(Scanner):
    """Scans Dockerfiles for security best practices."""
    
    def __init__(self):
        super().__init__("docker_scanner")
        self.dockerfile_checks = {
            "root_user": {
                "pattern": r"USER\s+root",
                "severity": Severity.MEDIUM,
                "description": "Container running as root user"
            },
            "no_tag": {
                "pattern": r"FROM\s+\w+$",
                "severity": Severity.MEDIUM,
                "description": "Base image without version tag"
            },
            "exposed_secrets": {
                "pattern": r"(password|secret|key)\s*[:=]\s*",
                "severity": Severity.HIGH,
                "description": "Potential secret in Dockerfile"
            },
        }
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for Docker security issues."""
        findings = []
        
        if os.path.isfile(target):
            if os.path.basename(target) == "Dockerfile" or target.endswith('.dockerfile'):
                findings.extend(self._scan_dockerfile(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file == "Dockerfile" or file.endswith('.dockerfile'):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_dockerfile(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_dockerfile(self, file_path: str) -> List[Finding]:
        """Scan a Dockerfile."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                lines = content.split('\n')
                
                for check_name, check_config in self.dockerfile_checks.items():
                    pattern = check_config["pattern"]
                    for line_num, line in enumerate(lines, 1):
                        if re.search(pattern, line, re.IGNORECASE):
                            finding = Finding(
                                finding_id=f"docker_{check_name}_{line_num}",
                                title=check_config["description"],
                                severity=check_config["severity"],
                                scanner_name=self.name,
                                description=f"Docker security issue: {check_name}"
                            )
                            finding.set_location(file_path, line_num)
                            findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning Dockerfile {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

