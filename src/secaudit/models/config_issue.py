"""Configuration issue model."""

from typing import Optional, Dict, Any
from secaudit.models.severity import Severity
from secaudit.models.location import Location


class ConfigIssue:
    """Represents a configuration security issue."""
    
    def __init__(self, issue_type: str, description: str, location: Location,
                 severity: Severity = Severity.MEDIUM):
        self.issue_type = issue_type
        self.description = description
        self.location = location
        self.severity = severity
        self.expected_value: Optional[str] = None
        self.actual_value: Optional[str] = None
        self.compliance_standard: Optional[str] = None
        self.metadata: Dict[str, Any] = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert config issue to dictionary."""
        result = {
            "issue_type": self.issue_type,
            "description": self.description,
            "location": self.location.to_dict(),
            "severity": self.severity.value,
            "metadata": self.metadata,
        }
        
        if self.expected_value:
            result["expected_value"] = self.expected_value
        if self.actual_value:
            result["actual_value"] = self.actual_value
        if self.compliance_standard:
            result["compliance_standard"] = self.compliance_standard
        
        return result

