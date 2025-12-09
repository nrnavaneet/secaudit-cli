"""Base reporter interface."""

from abc import ABC, abstractmethod
from typing import Any
from secaudit.models.scan_result import ScanResult


class BaseReporter(ABC):
    """Base class for report generators."""
    
    @abstractmethod
    def generate(self, result: ScanResult, output_path: str = None) -> Any:
        """Generate report from scan result."""
        pass
    
    @abstractmethod
    def get_format_name(self) -> str:
        """Get format name."""
        pass

