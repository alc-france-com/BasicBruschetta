# test_basicbruschetta.py
"""
Tests for BasicBruschetta module.
"""

import unittest
from basicbruschetta import BasicBruschetta

class TestBasicBruschetta(unittest.TestCase):
    """Test cases for BasicBruschetta class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BasicBruschetta()
        self.assertIsInstance(instance, BasicBruschetta)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BasicBruschetta()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
