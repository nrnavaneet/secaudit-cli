"""INI file parser."""

import configparser
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class IniParser(BaseParser):
    """Parser for INI configuration files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse INI file."""
        try:
            config = configparser.ConfigParser()
            config.read(file_path)
            result = {}
            for section in config.sections():
                result[section] = dict(config.items(section))
            return result
        except Exception as e:
            logger.error(f"Error parsing INI file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is INI."""
        return file_path.endswith(('.ini', '.cfg', '.conf'))
    
    def get_supported_extensions(self) -> list:
        return ['.ini', '.cfg', '.conf']

