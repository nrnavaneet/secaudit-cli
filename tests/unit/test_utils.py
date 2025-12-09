"""Tests for utility functions."""

import unittest
from secaudit.utils.string_utils import sanitize_string, mask_secret


class TestUtils(unittest.TestCase):
    """Test utility functions."""
    
    def test_sanitize_string(self):
        """Test string sanitization."""
        result = sanitize_string("test" * 50, max_length=10)
        self.assertTrue(len(result) <= 13)  # 10 + "..."
    
    def test_mask_secret(self):
        """Test secret masking."""
        result = mask_secret("secret12345")
        self.assertTrue(result.startswith("secr"))
        self.assertTrue("*" in result)

