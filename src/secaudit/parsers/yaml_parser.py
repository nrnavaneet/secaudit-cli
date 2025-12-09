"""YAML file parser."""

import yaml
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class YamlParser(BaseParser):
    """Parser for YAML files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse YAML file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return yaml.safe_load(f) or {}
        except Exception as e:
            logger.error(f"Error parsing YAML file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is YAML."""
        return file_path.endswith(('.yaml', '.yml'))
    
    def get_supported_extensions(self) -> list:
        return ['.yaml', '.yml']

