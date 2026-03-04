"""
Unit tests for find_matches function (Q2 6.2)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestFindMatches(unittest.TestCase):
    """Simple dummy test for find_matches to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import task6
            self.assertTrue(True, "Successfully imported task6 module")
        except ImportError:
            self.fail("Could not import task6 module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create simple test descriptors
            desc1 = np.array([[1, 2, 3], [4, 5, 6]])
            desc2 = np.array([[1, 2, 3], [7, 8, 9]])
            
            # Call the function with basic parameters
            result = task6.find_matches(desc1, desc2, 0.8)
            
            # Check output type (result could be empty list if not implemented yet)
            self.assertIsInstance(result, (list, np.ndarray), "Output should be a list or numpy array")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()
