"""Evidence model for security findings."""

from typing import Optional, Dict, Any, List


class Evidence:
    """Represents evidence for a security finding."""
    
    def __init__(self, evidence_type: str, content: str):
        self.evidence_type = evidence_type  # e.g., "code_snippet", "config", "log"
        self.content = content
        self.location: Optional[str] = None
        self.line_number: Optional[int] = None
        self.context_before: Optional[str] = None
        self.context_after: Optional[str] = None
        self.metadata: Dict[str, Any] = {}
    
    def set_location(self, file_path: str, line_number: int = None):
        """Set location for evidence."""
        self.location = file_path
        self.line_number = line_number
    
    def set_context(self, before: str = None, after: str = None):
        """Set context around evidence."""
        self.context_before = before
        self.context_after = after
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert evidence to dictionary."""
        result = {
            "evidence_type": self.evidence_type,
            "content": self.content,
            "metadata": self.metadata,
        }
        
        if self.location:
            result["location"] = self.location
        if self.line_number is not None:
            result["line_number"] = self.line_number
        if self.context_before:
            result["context_before"] = self.context_before
        if self.context_after:
            result["context_after"] = self.context_after
        
        return result

