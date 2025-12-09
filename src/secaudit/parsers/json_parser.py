"""JSON file parser."""

import json
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class JsonParser(BaseParser):
    """Parser for JSON files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error parsing JSON file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is JSON."""
        return file_path.endswith('.json')
    
    def get_supported_extensions(self) -> list:
        return ['.json']

