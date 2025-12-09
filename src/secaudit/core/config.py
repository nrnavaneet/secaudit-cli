"""Configuration management for scanners and engine."""

import os
import json
from typing import Dict, Any, Optional
from pathlib import Path


class ScanConfig:
    """Manages configuration for security scans."""
    
    def __init__(self, config_file: Optional[str] = None):
        self.config: Dict[str, Any] = {}
        self.config_file = config_file
        self._load_defaults()
        if config_file and os.path.exists(config_file):
            self._load_from_file(config_file)
        self._load_from_env()
    
    def _load_defaults(self):
        """Load default configuration."""
        self.config = {
            "enabled_scanners": [],
            "severity_threshold": "medium",
            "output_format": "json",
            "output_file": None,
            "exclude_patterns": [".git", "__pycache__", "*.pyc"],
            "max_file_size": 10 * 1024 * 1024,  # 10MB
            "parallel_workers": 4,
            "timeout": 300,  # 5 minutes
        }
    
    def _load_from_file(self, config_file: str):
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                file_config = json.load(f)
                self.config.update(file_config)
        except Exception as e:
            print(f"Warning: Could not load config from {config_file}: {e}")
    
    def _load_from_env(self):
        """Load configuration from environment variables."""
        env_mappings = {
            "SECAUDIT_SEVERITY_THRESHOLD": "severity_threshold",
            "SECAUDIT_OUTPUT_FORMAT": "output_format",
            "SECAUDIT_OUTPUT_FILE": "output_file",
            "SECAUDIT_MAX_FILE_SIZE": "max_file_size",
            "SECAUDIT_PARALLEL_WORKERS": "parallel_workers",
        }
        
        for env_var, config_key in env_mappings.items():
            value = os.getenv(env_var)
            if value:
                if config_key in ["max_file_size", "parallel_workers"]:
                    self.config[config_key] = int(value)
                else:
                    self.config[config_key] = value
    
    def get(self, key: str, default: Any = None) -> Any:
        """Get configuration value."""
        return self.config.get(key, default)
    
    def set(self, key: str, value: Any):
        """Set configuration value."""
        self.config[key] = value
    
    def get_scanner_config(self, scanner_name: str) -> Dict[str, Any]:
        """Get configuration for specific scanner."""
        return self.config.get("scanners", {}).get(scanner_name, {})
    
    def save(self, file_path: str):
        """Save configuration to file."""
        with open(file_path, 'w') as f:
            json.dump(self.config, f, indent=2)

