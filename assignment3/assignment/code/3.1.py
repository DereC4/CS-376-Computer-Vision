import numpy as np

data = np.load('task3/points_case_1.npy') 
num_points = data.shape[0]

#  If you have $k$ correspondences, the equation states that $b \in \mathbb{R}^{2k \times 1}$ and $A \in \mathbb{R}^{2k \times 6}$. Since each point gives you two equations, a dataset of $N$ points requires a matrix with $2N$ rows
A = np.zeros((2 * num_points, 6))
b = np.zeros((2 * num_points, 1))

for i in range(num_points):
    x_i, y_i, x_prime, y_prime = data[i]
    A[2*i]     = [x_i, y_i, 0,   0,   1, 0]
    b[2*i]     = x_prime
    A[2*i + 1] = [0,   0,   x_i, y_i, 0, 1]
    b[2*i + 1] = y_prime

# solve least squarep roblem
v, residuals, rank, s = np.linalg.lstsq(A, b, rcond=None) 

S = v[0:4].reshape(2, 2)
t = v[4:6].reshape(2, 1)

print("Matrix S:\n", S)
print("Vector t:\n", t)