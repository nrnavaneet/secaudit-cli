"""Compliance checking command."""

from secaudit.scanners.compliance_scanner import ComplianceScanner


def check_compliance(target: str, standard: str = "OWASP"):
    """Check compliance against security standard."""
    scanner = ComplianceScanner()
    context = {"standard": standard}
    return scanner.scan(target, context)

