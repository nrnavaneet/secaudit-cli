"""Validation command."""

from secaudit.core.validator import TargetValidator


def validate_target(target: str) -> bool:
    """Validate scan target."""
    try:
        TargetValidator.validate_path(target)
        return True
    except Exception:
        return False

