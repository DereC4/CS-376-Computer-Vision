"""
Unit tests for fit_homography function (Q1 4.1)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestFitHomography(unittest.TestCase):
    """Simple dummy test for fit_homography to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import homography
            self.assertTrue(True, "Successfully imported homography module")
        except ImportError:
            self.fail("Could not import homography module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create a simple test case with 4 correspondences
            test_points = np.array([
                [0, 0, 10, 10],
                [1, 0, 11, 10],
                [0, 1, 10, 11],
                [1, 1, 11, 11]
            ])
            
            # Call the function with basic parameters
            result = homography.fit_homography(test_points)
            
            # Check output type and shape
            self.assertIsInstance(result, np.ndarray, "Output should be a numpy array")
            self.assertEqual(result.shape, (3, 3), "Output should be a 3x3 matrix")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()
