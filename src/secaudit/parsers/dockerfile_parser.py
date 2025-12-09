"""Dockerfile parser."""

import re
from typing import Dict, Any, List
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class DockerfileParser(BaseParser):
    """Parser for Dockerfiles."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse Dockerfile."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            instructions = []
            for line in content.split('\n'):
                line = line.strip()
                if line and not line.startswith('#'):
                    match = re.match(r'^(\w+)\s+(.+)$', line)
                    if match:
                        instructions.append({
                            'instruction': match.group(1),
                            'value': match.group(2)
                        })
            
            return {
                'instructions': instructions,
                'raw_content': content
            }
        except Exception as e:
            logger.error(f"Error parsing Dockerfile {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is a Dockerfile."""
        return 'Dockerfile' in file_path or file_path.endswith('.dockerfile')
    
    def get_supported_extensions(self) -> list:
        return ['.dockerfile']

