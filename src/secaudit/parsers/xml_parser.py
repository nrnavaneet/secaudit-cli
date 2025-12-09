"""XML file parser."""

import xml.etree.ElementTree as ET
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class XmlParser(BaseParser):
    """Parser for XML files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse XML file."""
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            return self._element_to_dict(root)
        except Exception as e:
            logger.error(f"Error parsing XML file {file_path}: {e}")
            return {}
    
    def _element_to_dict(self, element) -> Dict[str, Any]:
        """Convert XML element to dictionary."""
        result = {}
        result['tag'] = element.tag
        result['attributes'] = element.attrib
        result['text'] = element.text
        result['children'] = [self._element_to_dict(child) for child in element]
        return result
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is XML."""
        return file_path.endswith('.xml')
    
    def get_supported_extensions(self) -> list:
        return ['.xml']

