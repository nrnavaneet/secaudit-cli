"""Validation utilities for scan targets and configurations."""

import os
from pathlib import Path
from typing import List, Optional
from secaudit.core.exception import ValidationException


class TargetValidator:
    """Validates scan targets before processing."""
    
    @staticmethod
    def validate_path(path: str) -> bool:
        """Validate that path exists."""
        if not os.path.exists(path):
            raise ValidationException(f"Path does not exist: {path}")
        return True
    
    @staticmethod
    def validate_file(file_path: str, max_size: Optional[int] = None) -> bool:
        """Validate file for scanning."""
        TargetValidator.validate_path(file_path)
        
        path = Path(file_path)
        if not path.is_file():
            raise ValidationException(f"Path is not a file: {file_path}")
        
        if max_size:
            file_size = path.stat().st_size
            if file_size > max_size:
                raise ValidationException(
                    f"File too large: {file_size} bytes (max: {max_size})"
                )
        
        return True
    
    @staticmethod
    def validate_directory(dir_path: str) -> bool:
        """Validate directory for scanning."""
        TargetValidator.validate_path(dir_path)
        
        path = Path(dir_path)
        if not path.is_dir():
            raise ValidationException(f"Path is not a directory: {dir_path}")
        
        return True
    
    @staticmethod
    def is_readable(path: str) -> bool:
        """Check if path is readable."""
        return os.access(path, os.R_OK)
    
    @staticmethod
    def should_exclude(path: str, exclude_patterns: List[str]) -> bool:
        """Check if path should be excluded from scanning."""
        path_str = str(path)
        for pattern in exclude_patterns:
            if pattern in path_str:
                return True
        return False

