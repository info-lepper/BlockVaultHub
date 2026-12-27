# test_blockvaulthub.py
"""
Tests for BlockVaultHub module.
"""

import unittest
from blockvaulthub import BlockVaultHub

class TestBlockVaultHub(unittest.TestCase):
    """Test cases for BlockVaultHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockVaultHub()
        self.assertIsInstance(instance, BlockVaultHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockVaultHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
