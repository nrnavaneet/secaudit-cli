"""File permission scanner."""

import os
import stat
from typing import List
from secaudit.scanners.base_scanner import Scanner
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class PermissionScanner(Scanner):
    """Scans for insecure file permissions."""
    
    def __init__(self):
        super().__init__("permission_scanner")
    
    def scan(self, target: str, context: dict = None) -> List[Finding]:
        """Scan target for permission issues."""
        findings = []
        
        if os.path.isfile(target):
            findings.extend(self._check_permissions(target))
        elif os.path.isdir(target):
            for root, dirs, files in os.walk(target):
                for file in files:
                    file_path = os.path.join(root, file)
                    findings.extend(self._check_permissions(file_path))
        
        self.stats["findings_count"] = len(findings)
        return findings
    
    def _check_permissions(self, file_path: str) -> List[Finding]:
        """Check file permissions."""
        findings = []
        
        try:
            file_stat = os.stat(file_path)
            mode = file_stat.st_mode
            
            # Check for world-writable files
            if mode & stat.S_IWOTH:
                finding = Finding(
                    finding_id=f"perm_world_writable_{file_path}",
                    title="World-writable file detected",
                    severity=Severity.MEDIUM,
                    scanner_name=self.name,
                    description="File is writable by all users"
                )
                finding.set_location(file_path)
                findings.append(finding)
            
            # Check for files with execute permission that shouldn't
            if mode & stat.S_IXUSR and not file_path.endswith(('.sh', '.py', '.exe')):
                # This is a heuristic, might have false positives
                pass
            
            self.stats["files_scanned"] += 1
        except Exception as e:
            logger.error(f"Error checking permissions for {file_path}: {e}")
            self.stats["errors_count"] += 1
        
        return findings

