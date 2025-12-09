"""Dependency scanner for checking package vulnerabilities."""

import os
import json
from typing import List, Dict
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.models.dependency import Dependency
from secaudit.models.vulnerability import Vulnerability
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class DependencyScanner(Scanner):
    """Scans dependency files for known vulnerabilities."""
    
    def __init__(self):
        super().__init__("dependency_scanner")
        self.dependency_files = {
            "requirements.txt": self._parse_requirements,
            "package.json": self._parse_package_json,
            "pom.xml": self._parse_pom_xml,
            "Gemfile": self._parse_gemfile,
        }
        # TODO: Load from vulnerability database
        self.known_vulnerabilities: Dict[str, List[Dict]] = {}
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for dependency vulnerabilities."""
        findings = []
        
        if os.path.isfile(target):
            if os.path.basename(target) in self.dependency_files:
                findings.extend(self._scan_dependency_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file in self.dependency_files:
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_dependency_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_dependency_file(self, file_path: str) -> List[Finding]:
        """Scan a dependency file."""
        findings = []
        filename = os.path.basename(file_path)
        parser = self.dependency_files.get(filename)
        
        if not parser:
            return findings
        
        try:
            dependencies = parser(file_path)
            for dep_name, dep_version in dependencies:
                # TODO: Check against vulnerability database
                if self._has_vulnerability(dep_name, dep_version):
                    finding = Finding(
                        finding_id=f"dep_{dep_name}_{dep_version}",
                        title=f"Vulnerable dependency: {dep_name} {dep_version}",
                        severity=Severity.HIGH,
                        scanner_name=self.name,
                        description=f"Package {dep_name} version {dep_version} has known vulnerabilities"
                    )
                    finding.set_location(file_path)
                    findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning dependency file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings
    
    def _parse_requirements(self, file_path: str) -> List[tuple]:
        """Parse Python requirements.txt file."""
        dependencies = []
        try:
            with open(file_path, 'r') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        parts = line.split('==')
                        if len(parts) == 2:
                            dependencies.append((parts[0].strip(), parts[1].strip()))
        except Exception as e:
            logger.error(f"Error parsing requirements.txt: {e}")
        return dependencies
    
    def _parse_package_json(self, file_path: str) -> List[tuple]:
        """Parse Node.js package.json file."""
        dependencies = []
        try:
            with open(file_path, 'r') as f:
                data = json.load(f)
                deps = data.get("dependencies", {})
                deps.update(data.get("devDependencies", {}))
                for name, version in deps.items():
                    # Remove version prefixes like ^, ~
                    clean_version = version.lstrip('^~>=<')
                    dependencies.append((name, clean_version))
        except Exception as e:
            logger.error(f"Error parsing package.json: {e}")
        return dependencies
    
    def _parse_pom_xml(self, file_path: str) -> List[tuple]:
        """Parse Maven pom.xml file."""
        # TODO: Implement XML parsing
        return []
    
    def _parse_gemfile(self, file_path: str) -> List[tuple]:
        """Parse Ruby Gemfile."""
        # TODO: Implement Gemfile parsing
        return []
    
    def _has_vulnerability(self, package_name: str, version: str) -> bool:
        """Check if package version has known vulnerabilities."""
        # TODO: Implement actual vulnerability checking
        return False

