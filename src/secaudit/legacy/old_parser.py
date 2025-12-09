"""Legacy parser implementation."""

import warnings

warnings.warn(
    "OldParser is deprecated. Use parsers from secaudit.parsers instead.",
    DeprecationWarning,
    stacklevel=2
)


class OldParser:
    """Deprecated parser class."""
    
    def parse(self, file_path):
        """Deprecated parse method."""
        # TODO: Remove in v2.0
        return {}

