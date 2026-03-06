import numpy as np
# For the entire RANSAC algorithm to fail, every single iteration must fail. If run k iterations, they all have to be bad batches for the algorithm to yield a bad result.
# total failure only happens if every single on fails
# 0.875^k <= 0.02 probability of failure
# k = log(0.02) / log(0.875)    
k = (np.log(0.02) / np.log(0.875))

print(k) 