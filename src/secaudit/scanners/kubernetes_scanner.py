"""Kubernetes scanner for K8s manifest security."""

import os
import yaml
from typing import List, Dict
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class KubernetesScanner(Scanner):
    """Scans Kubernetes manifests for security issues."""
    
    def __init__(self):
        super().__init__("kubernetes_scanner")
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for Kubernetes security issues."""
        findings = []
        
        k8s_files = ['deployment.yaml', 'service.yaml', 'configmap.yaml', 
                     'secret.yaml', 'pod.yaml']
        
        if os.path.isfile(target):
            if target.endswith(('.yaml', '.yml')):
                findings.extend(self._scan_k8s_file(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    if file.endswith(('.yaml', '.yml')):
                        file_path = os.path.join(root, file)
                        findings.extend(self._scan_k8s_file(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _scan_k8s_file(self, file_path: str) -> List[Finding]:
        """Scan a Kubernetes manifest file."""
        findings = []
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = yaml.safe_load(f)
                
                if not content:
                    return findings
                
                # Check for privileged containers
                if self._has_privileged_container(content):
                    finding = Finding(
                        finding_id=f"k8s_privileged_{file_path}",
                        title="Privileged container detected",
                        severity=Severity.HIGH,
                        scanner_name=self.name,
                        description="Container running in privileged mode"
                    )
                    finding.set_location(file_path)
                    findings.append(finding)
                
                # Check for default service account
                if self._uses_default_service_account(content):
                    finding = Finding(
                        finding_id=f"k8s_service_account_{file_path}",
                        title="Default service account used",
                        severity=Severity.MEDIUM,
                        scanner_name=self.name,
                        description="Pod using default service account"
                    )
                    finding.set_location(file_path)
                    findings.append(finding)
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error scanning K8s file {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings
    
    def _has_privileged_container(self, manifest: Dict) -> bool:
        """Check if manifest has privileged containers."""
        # TODO: Implement proper K8s manifest parsing
        return False
    
    def _uses_default_service_account(self, manifest: Dict) -> bool:
        """Check if pod uses default service account."""
        # TODO: Implement proper K8s manifest parsing
        return False

