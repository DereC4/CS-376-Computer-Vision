import unittest
import subprocess
import sys
import os

class TestBackpropScript(unittest.TestCase):
    """Test that backprop.py script produces expected output for f3 function"""
    
    def test_f3_function_output(self):
        """
        Test running: python backprop.py --function f3
        Expected output should show:
        - Output check passed for f3 (y=1) and f3 (y=2)
        - Gradcheck passed for f3 (y=1) and f3 (y=2)
        """
        script_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'code', 'backprop', 'backprop.py')
        
        try:
            # Run the script with f3 function from the backprop directory
            script_dir = os.path.dirname(script_path)
            result = subprocess.run([sys.executable, script_path, '--function', 'f3'], 
                                  capture_output=True, text=True, timeout=30, cwd=script_dir)
            
            # Check if script ran successfully
            if result.returncode != 0:
                print(f"Script failed with return code {result.returncode}")
                print(f"STDOUT: {result.stdout}")
                print(f"STDERR: {result.stderr}")
            self.assertEqual(result.returncode, 0, f"backprop.py failed to run successfully")
            
            # Check expected output content
            output = result.stdout
            
            # Should contain output check passed messages
            self.assertIn("Output check passed!", output, "Should show 'Output check passed!'")
            self.assertIn("f3 (y=1)", output, "Should show f3 (y=1) results")
            self.assertIn("f3 (y=2)", output, "Should show f3 (y=2) results")
            
            # Should contain gradcheck passed messages
            self.assertIn("Gradcheck passed!", output, "Should show 'Gradcheck passed!'")
            
            # Should contain final success messages
            self.assertIn("All output checks passed!", output, "Should show 'All output checks passed!'")
            self.assertIn("All gradchecks passed!", output, "Should show 'All gradchecks passed!'")
            
        except subprocess.TimeoutExpired:
            self.fail("backprop.py took too long to run (timeout)")
        except FileNotFoundError:
            self.fail(f"backprop.py not found at {script_path}")


if __name__ == '__main__':
    unittest.main()