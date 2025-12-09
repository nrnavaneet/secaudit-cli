"""Base scanner implementation."""

from secaudit.core.scanner import BaseScanner


class Scanner(BaseScanner):
    """Base implementation with common functionality."""
    
    def __init__(self, name: str, enabled: bool = True):
        super().__init__(name, enabled)
        self.stats = {
            "files_scanned": 0,
            "findings_count": 0,
            "errors_count": 0,
        }
    
    def reset_stats(self):
        """Reset scanner statistics."""
        self.stats = {
            "files_scanned": 0,
            "findings_count": 0,
            "errors_count": 0,
        }
    
    def get_stats(self) -> dict:
        """Get scanner statistics."""
        return self.stats.copy()

