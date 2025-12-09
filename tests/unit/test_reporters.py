"""Tests for reporters."""

import unittest
from secaudit.reporters.json_reporter import JsonReporter
from secaudit.models.scan_result import ScanResult


class TestReporters(unittest.TestCase):
    """Test reporter functionality."""
    
    def test_json_reporter(self):
        """Test JSON reporter."""
        reporter = JsonReporter()
        result = ScanResult("test")
        output = reporter.generate(result)
        self.assertIn("target", output)

