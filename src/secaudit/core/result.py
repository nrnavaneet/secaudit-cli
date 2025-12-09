"""Result aggregation and management."""

from typing import List, Dict, Any, Optional
from datetime import datetime
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity


class ScanResult:
    """Aggregates results from multiple scanners."""
    
    def __init__(self, target: str):
        self.target = target
        self.findings: List[Finding] = []
        self.errors: List[Dict[str, str]] = []
        self.start_time = datetime.now()
        self.end_time: Optional[datetime] = None
        self.scanner_stats: Dict[str, int] = {}
    
    def add_finding(self, finding: Finding):
        """Add a finding to results."""
        self.findings.append(finding)
        scanner_name = finding.scanner_name
        self.scanner_stats[scanner_name] = self.scanner_stats.get(scanner_name, 0) + 1
    
    def add_findings(self, findings: List[Finding]):
        """Add multiple findings."""
        for finding in findings:
            self.add_finding(finding)
    
    def add_error(self, scanner_name: str, error_message: str):
        """Record an error from a scanner."""
        self.errors.append({
            "scanner": scanner_name,
            "error": error_message,
            "timestamp": datetime.now().isoformat()
        })
    
    def finalize(self):
        """Finalize the scan result."""
        self.end_time = datetime.now()
    
    def get_duration(self) -> float:
        """Get scan duration in seconds."""
        if self.end_time:
            return (self.end_time - self.start_time).total_seconds()
        return (datetime.now() - self.start_time).total_seconds()
    
    def get_findings_by_severity(self, severity: Severity) -> List[Finding]:
        """Get findings filtered by severity."""
        return [f for f in self.findings if f.severity == severity]
    
    def get_critical_count(self) -> int:
        """Get count of critical findings."""
        return len(self.get_findings_by_severity(Severity.CRITICAL))
    
    def get_high_count(self) -> int:
        """Get count of high severity findings."""
        return len(self.get_findings_by_severity(Severity.HIGH))
    
    def get_medium_count(self) -> int:
        """Get count of medium severity findings."""
        return len(self.get_findings_by_severity(Severity.MEDIUM))
    
    def get_low_count(self) -> int:
        """Get count of low severity findings."""
        return len(self.get_findings_by_severity(Severity.LOW))
    
    def get_summary(self) -> Dict[str, Any]:
        """Get summary statistics."""
        return {
            "target": self.target,
            "total_findings": len(self.findings),
            "critical": self.get_critical_count(),
            "high": self.get_high_count(),
            "medium": self.get_medium_count(),
            "low": self.get_low_count(),
            "errors": len(self.errors),
            "duration_seconds": self.get_duration(),
            "scanner_stats": self.scanner_stats,
        }

