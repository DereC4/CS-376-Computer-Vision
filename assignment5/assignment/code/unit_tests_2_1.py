"""
Unit tests for find_fundamental_matrix function (Task 2.1)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestFindFundamentalMatrix(unittest.TestCase):
    """Simple dummy test for find_fundamental_matrix to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import task23
            self.assertTrue(True, "Successfully imported task23 module")
        except ImportError:
            self.fail("Could not import task23 module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create simple test data
            shape = (480, 640)
            pts1 = np.array([[100, 100], [200, 100], [300, 100], [100, 200], [200, 200], [300, 200], [100, 300], [200, 300]], dtype=float)
            pts2 = pts1 + np.array([10, 5])  # Simple translation
            
            # Call the function with basic parameters
            result = task23.find_fundamental_matrix(shape, pts1, pts2)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, np.ndarray, "Output should be a numpy array")
                self.assertEqual(result.shape, (3, 3), "Output should be a 3x3 matrix")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()