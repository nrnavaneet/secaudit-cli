"""Integration tests for scan flow."""

import unittest
from secaudit.core.engine import ScanEngine
from secaudit.scanners.vulnerability_scanner import VulnerabilityScanner


class TestScanFlow(unittest.TestCase):
    """Test complete scan flow."""
    
    def test_engine_scan(self):
        """Test engine scanning."""
        engine = ScanEngine()
        engine.register_scanner(VulnerabilityScanner())
        # TODO: Add actual test with test files

