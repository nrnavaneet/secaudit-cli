"""Gradle build file parser."""

import re
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class GradleParser(BaseParser):
    """Parser for Gradle build files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse Gradle build file."""
        dependencies = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Simple regex-based parsing
                pattern = r"implementation\s+['\"]([^'\"]+)['\"]"
                matches = re.findall(pattern, content)
                dependencies.extend(matches)
            
            return {'dependencies': dependencies}
        except Exception as e:
            logger.error(f"Error parsing Gradle file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is Gradle build file."""
        return file_path.endswith(('build.gradle', 'build.gradle.kts'))
    
    def get_supported_extensions(self) -> list:
        return []

