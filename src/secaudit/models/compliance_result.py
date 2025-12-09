"""Compliance checking result model."""

from typing import List, Dict, Any, Optional
from secaudit.models.status import ComplianceStatus
from secaudit.models.finding import Finding


class ComplianceResult:
    """Represents compliance check results."""
    
    def __init__(self, standard: str, version: Optional[str] = None):
        self.standard = standard  # e.g., "OWASP", "CIS", "PCI-DSS"
        self.version = version
        self.status = ComplianceStatus.PASS
        self.total_checks = 0
        self.passed_checks = 0
        self.failed_checks = 0
        self.warning_checks = 0
        self.findings: List[Finding] = []
        self.metadata: Dict[str, Any] = {}
    
    def add_finding(self, finding: Finding):
        """Add a compliance finding."""
        self.findings.append(finding)
        self.total_checks += 1
        
        if finding.severity.value == "critical" or finding.severity.value == "high":
            self.failed_checks += 1
            self.status = ComplianceStatus.FAIL
        elif finding.severity.value == "medium":
            self.warning_checks += 1
            if self.status == ComplianceStatus.PASS:
                self.status = ComplianceStatus.WARNING
        else:
            self.passed_checks += 1
    
    def get_compliance_score(self) -> float:
        """Calculate compliance score (0-100)."""
        if self.total_checks == 0:
            return 100.0
        return (self.passed_checks / self.total_checks) * 100.0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert compliance result to dictionary."""
        return {
            "standard": self.standard,
            "version": self.version,
            "status": self.status.value,
            "total_checks": self.total_checks,
            "passed_checks": self.passed_checks,
            "failed_checks": self.failed_checks,
            "warning_checks": self.warning_checks,
            "compliance_score": self.get_compliance_score(),
            "findings": [f.to_dict() for f in self.findings],
            "metadata": self.metadata,
        }

