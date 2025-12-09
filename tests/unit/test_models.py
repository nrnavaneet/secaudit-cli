"""Tests for data models."""

import unittest
from secaudit.models.finding import Finding
from secaudit.models.severity import Severity
from secaudit.models.location import Location


class TestModels(unittest.TestCase):
    """Test data models."""
    
    def test_finding_creation(self):
        """Test finding creation."""
        finding = Finding(
            finding_id="test-1",
            title="Test Finding",
            severity=Severity.HIGH,
            scanner_name="test_scanner"
        )
        self.assertEqual(finding.title, "Test Finding")
        self.assertEqual(finding.severity, Severity.HIGH)

