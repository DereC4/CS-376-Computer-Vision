import unittest
import subprocess
import sys
import os

class TestNeuralNetScripts(unittest.TestCase):
    """Test that neural network scripts produce expected output"""
    
    def test_gradcheck_layers(self):
        """
        Test running: python gradcheck_layers.py
        Expected output should show gradient checking results for all layer functions
        """
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'code', 'neuralnet', 'gradcheck_layers.py')
        
        try:
            # Run the script
            result = subprocess.run([sys.executable, script_path], 
                                  capture_output=True, text=True, timeout=30)
            
            # Check if script ran successfully
            self.assertEqual(result.returncode, 0, f"gradcheck_layers.py failed to run successfully")
            
            # Check expected output content
            output = result.stdout
            
            # Should contain gradient check information
            self.assertIn("gradient check", output.lower(), "Output should contain gradient check information")
            
        except subprocess.TimeoutExpired:
            self.fail("gradcheck_layers.py took too long to run (timeout)")
        except FileNotFoundError:
            self.fail(f"gradcheck_layers.py not found at {script_path}")
    
    def test_check_softmax_stability(self):
        """
        Test running: python check_softmax_stability.py
        Expected output should show softmax stability test results
        """
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'code', 'neuralnet', 'check_softmax_stability.py')
        
        try:
            # Run the script
            result = subprocess.run([sys.executable, script_path], 
                                  capture_output=True, text=True, timeout=30)
            
            # Check if script ran successfully
            self.assertEqual(result.returncode, 0, f"check_softmax_stability.py failed to run successfully")
            
            # Check expected output content
            output = result.stdout
            
            # Should contain softmax information
            self.assertIn("softmax", output.lower(), "Output should contain softmax information")
            
        except subprocess.TimeoutExpired:
            self.fail("check_softmax_stability.py took too long to run (timeout)")
        except FileNotFoundError:
            self.fail(f"check_softmax_stability.py not found at {script_path}")


if __name__ == '__main__':
    unittest.main()