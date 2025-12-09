"""Security finding model."""

from typing import Optional, Dict, Any
from datetime import datetime
from secaudit.models.severity import Severity
from secaudit.models.location import Location


class Finding:
    """Represents a security finding."""
    
    def __init__(self, finding_id: str, title: str, severity: Severity, 
                 scanner_name: str, description: str = ""):
        self.finding_id = finding_id
        self.title = title
        self.severity = severity
        self.scanner_name = scanner_name
        self.description = description
        self.location: Optional[Location] = None
        self.recommendation: Optional[str] = None
        self.evidence: Optional[str] = None
        self.tags: list = []
        self.metadata: Dict[str, Any] = {}
        self.timestamp = datetime.now()
    
    def set_location(self, file_path: str, line_number: int = None, 
                     column: int = None):
        """Set location information for finding."""
        self.location = Location(file_path, line_number, column)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert finding to dictionary."""
        result = {
            "finding_id": self.finding_id,
            "title": self.title,
            "severity": self.severity.value,
            "scanner_name": self.scanner_name,
            "description": self.description,
            "timestamp": self.timestamp.isoformat(),
            "tags": self.tags,
            "metadata": self.metadata,
        }
        
        if self.location:
            result["location"] = self.location.to_dict()
        if self.recommendation:
            result["recommendation"] = self.recommendation
        if self.evidence:
            result["evidence"] = self.evidence
        
        return result

