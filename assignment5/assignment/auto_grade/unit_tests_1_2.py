"""
Unit tests for compute_distance function (Task 1.2)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestComputeDistance(unittest.TestCase):
    """Simple dummy test for compute_distance to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import task1
            self.assertTrue(True, "Successfully imported task1 module")
        except ImportError:
            self.fail("Could not import task1 module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create simple test data
            pts2d = np.array([[100, 100], [200, 100], [100, 200], [200, 200]], dtype=float)
            pts3d = np.array([[0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 1, 0]], dtype=float)
            
            # Call the function with basic parameters
            result = task1.compute_distance(pts2d, pts3d)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, (int, float, np.number), "Output should be a number")
                self.assertGreaterEqual(result, 0.0, "Distance should be non-negative")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()