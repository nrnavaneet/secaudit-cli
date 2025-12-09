"""Legacy configuration implementation."""

import warnings

warnings.warn(
    "OldConfig is deprecated. Use ScanConfig from secaudit.core.config instead.",
    DeprecationWarning,
    stacklevel=2
)


class OldConfig:
    """Deprecated config class."""
    
    def __init__(self):
        self.settings = {}
    
    def load(self, file_path):
        """Deprecated load method."""
        # TODO: Remove in v2.0
        pass

