"""TOML file parser."""

import toml
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class TomlParser(BaseParser):
    """Parser for TOML files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse TOML file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return toml.load(f)
        except Exception as e:
            logger.error(f"Error parsing TOML file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is TOML."""
        return file_path.endswith('.toml')
    
    def get_supported_extensions(self) -> list:
        return ['.toml']

