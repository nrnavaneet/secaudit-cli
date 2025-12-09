"""Environment file parser."""

import re
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class EnvParser(BaseParser):
    """Parser for .env files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse .env file."""
        env_vars = {}
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        match = re.match(r'^([^=]+)=(.*)$', line)
                        if match:
                            key = match.group(1).strip()
                            value = match.group(2).strip()
                            env_vars[key] = value
            
            return {'variables': env_vars}
        except Exception as e:
            logger.error(f"Error parsing .env file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is .env."""
        return file_path.endswith('.env')
    
    def get_supported_extensions(self) -> list:
        return ['.env']

