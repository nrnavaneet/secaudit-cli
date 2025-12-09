"""Docker scanning command."""

from secaudit.scanners.docker_scanner import DockerScanner


def scan_docker(target: str):
    """Scan Docker files."""
    scanner = DockerScanner()
    return scanner.scan(target)

