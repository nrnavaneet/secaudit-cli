"""Python requirements.txt parser."""

from typing import Dict, Any, List
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class RequirementsParser(BaseParser):
    """Parser for Python requirements.txt files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse requirements.txt file."""
        dependencies = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#'):
                        # Parse package==version
                        if '==' in line:
                            parts = line.split('==')
                            dependencies.append({
                                'name': parts[0].strip(),
                                'version': parts[1].strip(),
                                'operator': '=='
                            })
                        elif '>=' in line:
                            parts = line.split('>=')
                            dependencies.append({
                                'name': parts[0].strip(),
                                'version': parts[1].strip(),
                                'operator': '>='
                            })
            
            return {'dependencies': dependencies}
        except Exception as e:
            logger.error(f"Error parsing requirements.txt {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is requirements.txt."""
        return file_path.endswith('requirements.txt')
    
    def get_supported_extensions(self) -> list:
        return []

