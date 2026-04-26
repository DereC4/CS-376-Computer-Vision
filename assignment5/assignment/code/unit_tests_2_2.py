"""
Unit tests for compute_epipoles function (Task 2.2)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestComputeEpipoles(unittest.TestCase):
    """Simple dummy test for compute_epipoles to verify autograder is working."""
    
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
            # Create simple test fundamental matrix
            F = np.array([[0, -0.1, 0.05], [0.1, 0, -0.02], [-0.05, 0.02, 0]], dtype=float)
            
            # Call the function with basic parameters
            result = task23.compute_epipoles(F)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, tuple, "Output should be a tuple")
                self.assertEqual(len(result), 2, "Output should have 2 elements")
                e1, e2 = result
                self.assertIsInstance(e1, np.ndarray, "First epipole should be a numpy array")
                self.assertIsInstance(e2, np.ndarray, "Second epipole should be a numpy array")
                self.assertEqual(e1.shape, (3,), "First epipole should be a 3D vector")
                self.assertEqual(e2.shape, (3,), "Second epipole should be a 3D vector")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()