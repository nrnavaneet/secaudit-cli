"""Scan context that provides information to scanners."""

from typing import Dict, Any, List
from pathlib import Path
import os


class ScanContext:
    """Context information passed to scanners during scanning."""
    
    def __init__(self, target_path: str, config: Dict[str, Any] = None):
        self.target_path = Path(target_path).resolve()
        self.config = config or {}
        self.metadata: Dict[str, Any] = {}
        self._initialize()
    
    def _initialize(self):
        """Initialize context with target information."""
        if self.target_path.is_file():
            self.metadata["type"] = "file"
            self.metadata["size"] = self.target_path.stat().st_size
            self.metadata["extension"] = self.target_path.suffix
        elif self.target_path.is_dir():
            self.metadata["type"] = "directory"
            self.metadata["file_count"] = self._count_files()
        else:
            self.metadata["type"] = "unknown"
    
    def _count_files(self) -> int:
        """Count files in directory."""
        count = 0
        try:
            for root, dirs, files in os.walk(self.target_path):
                count += len(files)
        except Exception:
            pass
        return count
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert context to dictionary."""
        return {
            "target_path": str(self.target_path),
            "config": self.config,
            "metadata": self.metadata,
        }
    
    def get_target_path(self) -> str:
        """Get target path as string."""
        return str(self.target_path)
    
    def is_file(self) -> bool:
        """Check if target is a file."""
        return self.target_path.is_file()
    
    def is_directory(self) -> bool:
        """Check if target is a directory."""
        return self.target_path.is_dir()
    
    def get_file_list(self, extensions: List[str] = None) -> List[str]:
        """Get list of files in target directory."""
        files = []
        if not self.is_directory():
            return files
        
        for root, dirs, filenames in os.walk(self.target_path):
            for filename in filenames:
                filepath = os.path.join(root, filename)
                if extensions:
                    if any(filepath.endswith(ext) for ext in extensions):
                        files.append(filepath)
                else:
                    files.append(filepath)
        return files

