"""Tests for scanner base class."""

import unittest
from secaudit.scanners.base_scanner import Scanner


class TestScanner(unittest.TestCase):
    """Test scanner base functionality."""
    
    def test_scanner_initialization(self):
        """Test scanner initialization."""
        scanner = Scanner("test_scanner")
        self.assertEqual(scanner.name, "test_scanner")
        self.assertTrue(scanner.is_enabled())

