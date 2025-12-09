"""Configuration utility functions."""

import json
import os
from typing import Dict, Any, Optional
from pathlib import Path


def load_config_file(file_path: str) -> Optional[Dict[str, Any]]:
    """Load configuration from JSON file."""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except Exception:
        return None


def save_config_file(config: Dict[str, Any], file_path: str):
    """Save configuration to JSON file."""
    with open(file_path, 'w') as f:
        json.dump(config, f, indent=2)


def get_config_path() -> Path:
    """Get default configuration directory path."""
    home = Path.home()
    config_dir = home / ".secaudit"
    config_dir.mkdir(exist_ok=True)
    return config_dir

