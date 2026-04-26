"""
Unit tests for improve_image function (Q3 7.1)
Simple dummy tests for students to verify their implementation.
"""
import unittest
import numpy as np

class TestImproveImage(unittest.TestCase):
    """Simple dummy test for improve_image to verify autograder is working."""
    
    def test_dummy_test(self):
        """Dummy test that always passes to verify autograder functionality."""
        # Simple test that checks basic numpy functionality
        arr = np.array([1, 2, 3])
        expected = np.array([1, 2, 3])
        np.testing.assert_array_equal(arr, expected)
        
        # Test that we can import the student's code
        try:
            import task7
            self.assertTrue(True, "Successfully imported task7 module")
        except ImportError:
            self.fail("Could not import task7 module")
        
        # Test function call with simple input to check input/output types
        try:
            # Create simple test images
            scene = np.random.randint(0, 255, (200, 300, 3), dtype=np.uint8)
            template = np.random.randint(0, 255, (50, 50, 3), dtype=np.uint8)
            transfer = np.random.randint(0, 255, (50, 50, 3), dtype=np.uint8)
            
            # Call the function with basic parameters
            result = task7.improve_image(scene, template, transfer)
            
            # Check output type (result could be None if not implemented yet)
            if result is not None:
                self.assertIsInstance(result, np.ndarray, "Output should be a numpy array")
                self.assertEqual(len(result.shape), 3, "Output should have 3 dimensions")
                self.assertEqual(result.shape[2], 3, "Output should have 3 channels")
                self.assertEqual(result.shape, scene.shape, "Output should have same shape as scene")
            
        except Exception as e:
            self.fail(f"Function call failed: {str(e)}")

if __name__ == '__main__':
    unittest.main() 