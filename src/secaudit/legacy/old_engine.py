"""Legacy engine implementation."""

import warnings

warnings.warn(
    "OldEngine is deprecated. Use ScanEngine from secaudit.core.engine instead.",
    DeprecationWarning,
    stacklevel=2
)


class OldEngine:
    """Deprecated engine class."""
    
    def __init__(self):
        self.name = "old_engine"
    
    def run(self, target):
        """Deprecated run method."""
        # TODO: Remove in v2.0
        return {}

