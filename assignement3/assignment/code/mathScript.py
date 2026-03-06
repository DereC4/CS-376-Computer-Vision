import numpy as np
# For the entire RANSAC algorithm to fail, every single iteration must fail. If run k iterations, they all have to be bad batches for the algorithm to yield a bad result.
k = np.ceil(np.log(0.02) / np.log(0.875))

print(int(k)) 