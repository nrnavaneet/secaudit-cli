"""Recommendation model for fixing security issues."""

from typing import Optional, List, Dict, Any
from secaudit.models.severity import Severity


class Recommendation:
    """Represents a recommendation for fixing a security issue."""
    
    def __init__(self, title: str, description: str, 
                 severity: Severity = Severity.MEDIUM):
        self.title = title
        self.description = description
        self.severity = severity
        self.steps: List[str] = []
        self.code_examples: List[str] = []
        self.references: List[str] = []
        self.estimated_effort: Optional[str] = None
        self.metadata: Dict[str, Any] = {}
    
    def add_step(self, step: str):
        """Add a remediation step."""
        self.steps.append(step)
    
    def add_code_example(self, example: str):
        """Add a code example."""
        self.code_examples.append(example)
    
    def add_reference(self, url: str):
        """Add a reference URL."""
        self.references.append(url)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert recommendation to dictionary."""
        result = {
            "title": self.title,
            "description": self.description,
            "severity": self.severity.value,
            "steps": self.steps,
            "code_examples": self.code_examples,
            "references": self.references,
            "metadata": self.metadata,
        }
        
        if self.estimated_effort:
            result["estimated_effort"] = self.estimated_effort
        
        return result

