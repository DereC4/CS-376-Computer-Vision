"""
Homography fitting functions
You should write these
"""
import numpy as np
from common import homography_transform
import matplotlib.pyplot as plt

def fit_homography(XY):
    '''
    Given a set of N correspondences XY of the form [x,y,x',y'],
    fit a homography from [x,y,1] to [x',y',1].
    
    Input - XY: an array with size(N,4), each row contains two
            points in the form [x_i, y_i, x'_i, y'_i] (1,4)
    Output -H: a (3,3) homography matrix that (if the correspondences can be
            described by a homography) satisfies [x',y',1]^T === H [x,y,1]^T

    '''
#     we want to find a 3x3 matrix H mapping poitns to target point p1 such that p1 = H p
# two vectors r the same 2D point if they are proportional to each other
# we use 9 column vector h to represent the H matrix
# Av = lv 
# A is transformation matrix
# v is eigenvector
# l is eigenvalue
# u can rewrite error A h = 0 using vectors
    H = None
    N = XY.shape[0]
    A = np.zeros((2 * N, 9))
    for i in range(N):
        x, y, x_prime, y_prime = XY[i]
        A[2*i] = [0, 0, 0, -x, -y, -1, y_prime * x, y_prime * y, y_prime]
        A[2*i + 1] = [x, y, 1, 0, 0, 0, -x_prime * x, -x_prime * y, -x_prime]
    AtA = A.T @ A
    
    eigenvalues, eigenvectors = np.linalg.eigh(AtA)
    
    min_idx = np.argmin(eigenvalues)
    h = eigenvectors[:, min_idx]
    
    H = h.reshape((3, 3))
    
    H = H / H[2, 2]
    
    return H


def RANSAC_fit_homography(XY, eps=1, nIters=1000):
    '''
    Perform RANSAC to find the homography transformation 
    matrix which has the most inliers
        
    Input - XY: an array with size(N,4), each row contains two
            points in the form [x_i, y_i, x'_i, y'_i] (1,4)
            eps: threshold distance for inlier calculation
            nIters: number of iteration for running RANSAC
    Output - bestH: a (3,3) homography matrix fit to the 
                    inliers from the best model.

    Hints:
    a) Sample without replacement. Otherwise you risk picking a set of points
       that have a duplicate.
    b) *Re-fit* the homography after you have found the best inliers
    '''
    bestH, bestCount, bestInliers = np.eye(3), -1, np.zeros((XY.shape[0],))
    bestRefit = np.eye(3)
    N = XY.shape[0]
    
    src_pts = XY[:, :2]
    dst_pts = XY[:, 2:]

    for i in range(nIters):
        idx = np.random.choice(N, 4, replace=False)
        sample = XY[idx]
        
        H_cand = fit_homography(sample)
        if H_cand is None: 
            continue
        
        pred_dst = homography_transform(src_pts, H_cand)
        
        dist = np.linalg.norm(pred_dst - dst_pts, axis=1)
        
        current_inliers = dist < eps
        count = np.sum(current_inliers)
        if count > bestCount:
            bestCount = count
            bestInliers = current_inliers
            bestH = H_cand
    bestRefit = bestH
    if bestCount >= 4:
        bestRefit = fit_homography(XY[bestInliers])
    
    return bestRefit

if __name__ == "__main__":
    #If you want to test your homography, you may want write any code here, safely
    #enclosed by a if __name__ == "__main__": . This will ensure that if you import
    #the code, you don't run your test code too
    for case_num in [1, 4]:
        data = np.load(f'task4/points_case_{case_num}.npy')
        H = fit_homography(data) 
        
        print(f"H Matrix for points_case_{case_num}.npy:")
        print(H)
        print()

    for case_num in [5, 9]:
        data = np.load(f'task4/points_case_{case_num}.npy')
        N = data.shape[0]
        H = fit_homography(data)
        
        original_xy = data[:, 0:2]
        target_xy = data[:, 2:4]
        homo_original = np.hstack((original_xy, np.ones((N, 1))))
        homo_predicted = (H @ homo_original.T).T
        predicted_x = homo_predicted[:, 0] / homo_predicted[:, 2]
        predicted_y = homo_predicted[:, 1] / homo_predicted[:, 2]
        
        plt.scatter(original_xy[:, 0], original_xy[:, 1], 1, c='blue', label='Original')
        plt.scatter(target_xy[:, 0], target_xy[:, 1], 1, c='green', label='Target')
        plt.scatter(predicted_x, predicted_y, 1, c='red', label='Transformed')
        
        plt.legend()
        plt.title(f'Homography Transform: points_case_{case_num}.npy')
        
        plt.savefig(f'Report_4.2_points_case_{case_num}.png')
        plt.close()
