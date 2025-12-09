"""Dependency model."""

from typing import Optional, Dict, Any, List
from secaudit.models.vulnerability import Vulnerability


class Dependency:
    """Represents a software dependency."""
    
    def __init__(self, name: str, version: str, package_type: str = "unknown"):
        self.name = name
        self.version = version
        self.package_type = package_type
        self.vulnerabilities: List[Vulnerability] = []
        self.license: Optional[str] = None
        self.latest_version: Optional[str] = None
        self.deprecated: bool = False
        self.metadata: Dict[str, Any] = {}
    
    def add_vulnerability(self, vulnerability: Vulnerability):
        """Add a vulnerability to this dependency."""
        self.vulnerabilities.append(vulnerability)
    
    def has_vulnerabilities(self) -> bool:
        """Check if dependency has vulnerabilities."""
        return len(self.vulnerabilities) > 0
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert dependency to dictionary."""
        result = {
            "name": self.name,
            "version": self.version,
            "package_type": self.package_type,
            "vulnerabilities": [v.to_dict() for v in self.vulnerabilities],
            "deprecated": self.deprecated,
            "metadata": self.metadata,
        }
        
        if self.license:
            result["license"] = self.license
        if self.latest_version:
            result["latest_version"] = self.latest_version
        
        return result

