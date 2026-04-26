"""
Unit tests for draw_matches function (Q2 6.3)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestDrawMatches(unittest.TestCase):
    """Simple dummy test for draw_matches to verify autograder is working."""
    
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
            # Create simple test images and data with compatible dimensions
            img1 = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
            img2 = np.random.randint(0, 255, (80, 100, 3), dtype=np.uint8)  # Same width as img1
            kp1 = np.array([[10, 20], [30, 40]])
            kp2 = np.array([[15, 25], [35, 45]])
            matches = np.array([[0, 0], [1, 1]])
            
            # Call the function with basic parameters
            result = task6.draw_matches(img1, img2, kp1, kp2, matches)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, np.ndarray, "Output should be a numpy array")
                self.assertEqual(len(result.shape), 3, "Output should have 3 dimensions")
                self.assertEqual(result.shape[2], 3, "Output should have 3 channels")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main()
