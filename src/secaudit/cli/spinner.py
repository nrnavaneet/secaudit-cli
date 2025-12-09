"""Loading spinner utilities."""

import sys
import time
import threading
from typing import Optional


class Spinner:
    """Simple loading spinner."""
    
    def __init__(self, message: str = "Loading"):
        self.message = message
        self.spinner_chars = "|/-\\"
        self.running = False
        self.thread: Optional[threading.Thread] = None
    
    def start(self):
        """Start spinner."""
        self.running = True
        self.thread = threading.Thread(target=self._spin)
        self.thread.daemon = True
        self.thread.start()
    
    def stop(self):
        """Stop spinner."""
        self.running = False
        if self.thread:
            self.thread.join()
        sys.stdout.write('\r' + ' ' * (len(self.message) + 10) + '\r')
        sys.stdout.flush()
    
    def _spin(self):
        """Spin animation."""
        i = 0
        while self.running:
            sys.stdout.write(f'\r{self.message} {self.spinner_chars[i % len(self.spinner_chars)]}')
            sys.stdout.flush()
            time.sleep(0.1)
            i += 1

