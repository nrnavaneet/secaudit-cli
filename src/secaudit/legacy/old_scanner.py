"""Legacy scanner implementation."""

import warnings

warnings.warn(
    "OldScanner is deprecated. Use scanners from secaudit.scanners instead.",
    DeprecationWarning,
    stacklevel=2
)


class OldScanner:
    """Deprecated scanner class."""
    
    def __init__(self):
        self.name = "old_scanner"
    
    def scan(self, target):
        """Deprecated scan method."""
        # TODO: Remove in v2.0
        return []

