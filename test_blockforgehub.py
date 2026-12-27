# test_blockforgehub.py
"""
Tests for BlockForgeHub module.
"""

import unittest
from blockforgehub import BlockForgeHub

class TestBlockForgeHub(unittest.TestCase):
    """Test cases for BlockForgeHub class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockForgeHub()
        self.assertIsInstance(instance, BlockForgeHub)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockForgeHub()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
