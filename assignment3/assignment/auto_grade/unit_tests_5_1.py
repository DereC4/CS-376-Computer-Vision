"""
Unit tests for make_synthetic_view function (Q2 5.1)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestMakeSyntheticView(unittest.TestCase):
    """Simple dummy test for make_synthetic_view to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import task5
            self.assertTrue(True, "Successfully imported task5 module")
        except ImportError:
            self.fail("Could not import task5 module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create a simple test image
            test_img = np.random.randint(0, 255, (100, 100, 3), dtype=np.uint8)
            
            # Create test corners and size
            test_corners = np.array([
                [10, 10],  # top-left
                [80, 10],  # top-right
                [80, 60],  # bottom-right
                [10, 60]   # bottom-left
            ])
            test_size = np.array([5, 7])  # height=5, width=7 inches
            
            # Call the function with basic parameters
            result = task5.make_synthetic_view(test_img, test_corners, test_size)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, np.ndarray, "Output should be a numpy array")
                self.assertEqual(len(result.shape), 3, "Output should have 3 dimensions")
                self.assertEqual(result.shape[2], 3, "Output should have 3 channels")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main() 