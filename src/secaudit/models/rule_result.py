"""Rule execution result model."""

from typing import List, Dict, Any, Optional
from secaudit.models.finding import Finding
from secaudit.core.rule import SecurityRule


class RuleResult:
    """Represents the result of executing a security rule."""
    
    def __init__(self, rule: SecurityRule):
        self.rule = rule
        self.matched = False
        self.findings: List[Finding] = []
        self.execution_time: float = 0.0
        self.error: Optional[str] = None
        self.metadata: Dict[str, Any] = {}
    
    def add_finding(self, finding: Finding):
        """Add a finding from rule execution."""
        self.findings.append(finding)
        self.matched = True
    
    def set_error(self, error_message: str):
        """Record an error during rule execution."""
        self.error = error_message
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert rule result to dictionary."""
        return {
            "rule": self.rule.to_dict(),
            "matched": self.matched,
            "findings": [f.to_dict() for f in self.findings],
            "execution_time": self.execution_time,
            "error": self.error,
            "metadata": self.metadata,
        }

