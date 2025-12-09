"""Kubernetes manifest parser."""

import yaml
from typing import Dict, Any, List
from secaudit.parsers.base_parser import BaseParser
from secaudit.utils.logging_utils import get_logger

logger = get_logger(__name__)


class KubernetesParser(BaseParser):
    """Parser for Kubernetes YAML manifests."""
    
    def parse(self, file_path: str) -> Dict[str, Any]:
        """Parse Kubernetes manifest."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = yaml.safe_load_all(f)
                resources = list(content)
                return {
                    'resources': resources,
                    'resource_count': len(resources)
                }
        except Exception as e:
            logger.error(f"Error parsing K8s manifest {file_path}: {e}")
            return {}
    
    def can_parse(self, file_path: str) -> bool:
        """Check if file is K8s manifest."""
        return file_path.endswith(('.yaml', '.yml'))
    
    def get_supported_extensions(self) -> list:
        return ['.yaml', '.yml']

