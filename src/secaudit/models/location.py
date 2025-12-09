"""Location information for findings."""

from typing import Optional


class Location:
    """Represents a code location."""
    
    def __init__(self, file_path: str, line_number: Optional[int] = None,
                 column: Optional[int] = None):
        self.file_path = file_path
        self.line_number = line_number
        self.column = column
    
    def to_dict(self) -> dict:
        """Convert location to dictionary."""
        result = {"file_path": self.file_path}
        if self.line_number is not None:
            result["line_number"] = self.line_number
        if self.column is not None:
            result["column"] = self.column
        return result
    
    def __str__(self) -> str:
        """String representation of location."""
        parts = [self.file_path]
        if self.line_number is not None:
            parts.append(f"line {self.line_number}")
            if self.column is not None:
                parts.append(f"col {self.column}")
        return ":".join(parts)

