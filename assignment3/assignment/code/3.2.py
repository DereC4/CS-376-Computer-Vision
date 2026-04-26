import numpy as np
import matplotlib.pyplot as plt

data = np.load('points_case_1.npy')

original_xy = data[:, 0:2] 
target_xy = data[:, 2:4]
# S and t are the variables you solved for in Task 3.1
# Transpose original_xy to be a 2xN matrix so it can multiply with the 2x2 S matrix
# Then transpose it back to Nx2 so it matches the shape of the other point arrays
predicted_xy = (S @ original_xy.T).T + t.T