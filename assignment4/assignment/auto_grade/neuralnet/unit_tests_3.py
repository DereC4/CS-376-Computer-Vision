import unittest
import subprocess
import sys
import os

class TestClassifierScript(unittest.TestCase):
    """Test that classifier script produces expected output"""
    
    def test_gradcheck_classifier(self):
        """
        Test running: python gradcheck_classifier.py
        Expected output should show gradient checking results for classifiers
        """
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'code', 'neuralnet', 'gradcheck_classifier.py')
        
        try:
            # Run the script
            result = subprocess.run([sys.executable, script_path], 
                                  capture_output=True, text=True, timeout=30)
            
            # Check if script ran successfully
            self.assertEqual(result.returncode, 0, f"gradcheck_classifier.py failed to run successfully")
            
            # Check expected output content
            output = result.stdout
            
            # Should contain gradient check information
            self.assertIn("gradient check", output.lower(), "Output should contain gradient check information")
            
        except subprocess.TimeoutExpired:
            self.fail("gradcheck_classifier.py took too long to run (timeout)")
        except FileNotFoundError:
            self.fail(f"gradcheck_classifier.py not found at {script_path}")


if __name__ == '__main__':
    unittest.main()