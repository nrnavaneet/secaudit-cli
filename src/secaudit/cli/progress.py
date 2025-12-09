"""Progress bar utilities."""

from typing import Optional


class ProgressBar:
    """Simple progress bar."""
    
    def __init__(self, total: int, width: int = 50):
        self.total = total
        self.width = width
        self.current = 0
    
    def update(self, value: int):
        """Update progress."""
        self.current = min(value, self.total)
        self._display()
    
    def increment(self):
        """Increment progress by 1."""
        self.update(self.current + 1)
    
    def _display(self):
        """Display progress bar."""
        percent = (self.current / self.total) * 100 if self.total > 0 else 0
        filled = int(self.width * self.current / self.total) if self.total > 0 else 0
        bar = '=' * filled + '-' * (self.width - filled)
        print(f"\r[{bar}] {percent:.1f}%", end='', flush=True)
    
    def finish(self):
        """Finish progress bar."""
        self.update(self.total)
        print()

