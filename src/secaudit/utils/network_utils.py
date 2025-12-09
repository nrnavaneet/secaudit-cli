"""Network utility functions."""

import socket
from typing import Optional, Tuple
import requests


def check_port_open(host: str, port: int, timeout: float = 1.0) -> bool:
    """Check if port is open."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception:
        return False


def make_http_request(url: str, method: str = "GET", timeout: int = 5) -> Optional[requests.Response]:
    """Make HTTP request."""
    try:
        return requests.request(method, url, timeout=timeout)
    except Exception:
        return None

