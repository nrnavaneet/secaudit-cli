"""Node.js package.json parser."""

import json
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class PackageJsonParser(BaseParser):
    """Parser for package.json files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse package.json file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return {
                    'name': data.get('name'),
                    'version': data.get('version'),
                    'dependencies': data.get('dependencies', {}),
                    'devDependencies': data.get('devDependencies', {}),
                    'scripts': data.get('scripts', {}),
                }
        except Exception as e:
            logger.error(f"Error parsing package.json {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is package.json."""
        return file_path.endswith('package.json')
    
    def get_supported_extensions(self) -> list:
        return []

