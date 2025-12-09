"""Terraform file parser."""

import re
from typing import Dict, Any
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class TerraformParser(BaseParser):
    """Parser for Terraform files."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse Terraform file."""
        resources = []
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Simple regex-based parsing
                pattern = r'resource\s+["\']([^"\']+)["\']\s+["\']([^"\']+)["\']'
                matches = re.findall(pattern, content)
                for resource_type, resource_name in matches:
                    resources.append({
                        'type': resource_type,
                        'name': resource_name
                    })
            
            return {'resources': resources}
        except Exception as e:
            logger.error(f"Error parsing Terraform file {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is Terraform."""
        return file_path.endswith(('.tf', '.tfvars'))
    
    def get_supported_extensions(self) -> list:
        return ['.tf', '.tfvars']

