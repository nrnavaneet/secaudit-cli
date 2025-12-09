"""Configuration management command."""

from secaudit.core.config import ScanConfig


def load_config(file_path: str) -> ScanConfig:
    """Load configuration from file."""
    return ScanConfig(file_path)


def save_config(config: ScanConfig, file_path: str):
    """Save configuration to file."""
    config.save(file_path)

