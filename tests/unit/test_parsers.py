"""Tests for parsers."""

import unittest
from secaudit.parsers.json_parser import JsonParser


class TestParsers(unittest.TestCase):
    """Test parser functionality."""
    
    def test_json_parser(self):
        """Test JSON parser."""
        parser = JsonParser()
        self.assertTrue(parser.can_parse("test.json"))
        self.assertFalse(parser.can_parse("test.txt"))

