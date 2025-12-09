"""Secret detection model."""

from typing import Optional, Dict, Any
from secaudit.models.severity import Severity
from secaudit.models.location import Location


class Secret:
    """Represents a detected secret or credential."""
    
    def __init__(self, secret_type: str, value: str, location: Location,
                 severity: Severity = Severity.HIGH):
        self.secret_type = secret_type  # e.g., "api_key", "password", "token"
        self.value = value
        self.location = location
        self.severity = severity
        self.confidence: float = 1.0
        self.context: Optional[str] = None
        self.metadata: Dict[str, Any] = {}
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert secret to dictionary."""
        return {
            "secret_type": self.secret_type,
            "value": self.value[:20] + "..." if len(self.value) > 20 else self.value,
            "location": self.location.to_dict(),
            "severity": self.severity.value,
            "confidence": self.confidence,
            "context": self.context,
            "metadata": self.metadata,
        }

