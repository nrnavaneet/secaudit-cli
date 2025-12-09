"""Base parser interface."""

from abc import ABC, abstractmethod
from typing import Dict, Any, List


class BaseParser(ABC):
    """Base class for file parsers."""
    
    @abstractmethod
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse file and return structured data."""
        pass
    
    @abstractmethod
    def can_parse(self, file_path: str) -> bool:
        """Check if parser can handle this file."""
        pass
    
    def get_supported_extensions(self) -> List[str]:
        """Get list of supported file extensions."""
        return []

