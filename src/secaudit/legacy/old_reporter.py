"""Legacy reporter implementation."""

import warnings

warnings.warn(
    "OldReporter is deprecated. Use reporters from secaudit.reporters instead.",
    DeprecationWarning,
    stacklevel=2
)


class OldReporter:
    """Deprecated reporter class."""
    
    def generate(self, result):
        """Deprecated generate method."""
        # TODO: Remove in v2.0
        return ""

