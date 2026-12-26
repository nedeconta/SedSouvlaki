# test_sedsouvlaki.py
"""
Tests for SedSouvlaki module.
"""

import unittest
from sedsouvlaki import SedSouvlaki

class TestSedSouvlaki(unittest.TestCase):
    """Test cases for SedSouvlaki class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = SedSouvlaki()
        self.assertIsInstance(instance, SedSouvlaki)
        
    def test_run_method(self):
        """Test the run method."""
        instance = SedSouvlaki()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
