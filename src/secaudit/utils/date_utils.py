"""Date and time utilities."""

from datetime import datetime, timedelta
from typing import Optional


def parse_date(date_string: str) -> Optional[datetime]:
    """Parse date string to datetime."""
    try:
        return datetime.fromisoformat(date_string)
    except Exception:
        return None


def is_recent(date: datetime, days: int = 30) -> bool:
    """Check if date is within recent days."""
    threshold = datetime.now() - timedelta(days=days)
    return date >= threshold

