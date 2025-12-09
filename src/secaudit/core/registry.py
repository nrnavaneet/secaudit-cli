"""Scanner registry for managing available scanners."""

from typing import List, Dict, Optional
from secaudit.core.scanner import BaseScanner
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class ScannerRegistry:
    """Registry for managing and retrieving scanners."""
    
    def __init__(self):
        self._scanners: Dict[str, BaseScanner] = {}
    
    def register(self, scanner: BaseScanner):
        """Register a scanner."""
        if scanner.name in self._scanners:
            logger.warning(f"Scanner {scanner.name} already registered, overwriting")
        self._scanners[scanner.name] = scanner
        logger.debug(f"Registered scanner: {scanner.name}")
    
    def unregister(self, scanner_name: str):
        """Unregister a scanner."""
        if scanner_name in self._scanners:
            del self._scanners[scanner_name]
            logger.debug(f"Unregistered scanner: {scanner_name}")
    
    def get(self, scanner_name: str) -> Optional[BaseScanner]:
        """Get a scanner by name."""
        return self._scanners.get(scanner_name)
    
    def get_scanners(self, scanner_names: Optional[List[str]] = None) -> List[BaseScanner]:
        """
        Get list of scanners.
        
        Args:
            scanner_names: List of scanner names to retrieve. If None, returns all.
            
        Returns:
            List of scanner instances
        """
        if scanner_names is None:
            return list(self._scanners.values())
        
        scanners = []
        for name in scanner_names:
            scanner = self._scanners.get(name)
            if scanner:
                scanners.append(scanner)
            else:
                logger.warning(f"Scanner not found: {name}")
        return scanners
    
    def get_all_names(self) -> List[str]:
        """Get all registered scanner names."""
        return list(self._scanners.keys())
    
    def get_enabled_scanners(self) -> List[BaseScanner]:
        """Get all enabled scanners."""
        return [s for s in self._scanners.values() if s.is_enabled()]
    
    def count(self) -> int:
        """Get total number of registered scanners."""
        return len(self._scanners)

