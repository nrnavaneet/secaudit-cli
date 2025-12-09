"""Base scanner interface and common functionality."""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from secaudit.models.finding import Finding
from secaudit.models.scan_result import ScanResult


class BaseScanner(ABC):
    """Base class for all security scanners."""
    
    def __init__(self, name: str, enabled: bool = True):
        self.name = name
        self.enabled = enabled
        self.config: Dict[str, Any] = {}
    
    @abstractmethod
    def scan(self, target: str, context: Dict[str, Any] = None) -> List[Finding]:
        """
        Perform security scan on target.
        
        Args:
            target: Path or identifier of target to scan
            context: Additional context for scanning
            
        Returns:
            List of security findings
        """
        pass
    
    def configure(self, config: Dict[str, Any]):
        """Configure scanner with settings."""
        self.config.update(config)
    
    def is_enabled(self) -> bool:
        """Check if scanner is enabled."""
        return self.enabled
    
    def validate_target(self, target: str) -> bool:
        """Validate if target is suitable for this scanner."""
        return True
    
    def get_supported_extensions(self) -> List[str]:
        """Get list of file extensions this scanner supports."""
        return []

