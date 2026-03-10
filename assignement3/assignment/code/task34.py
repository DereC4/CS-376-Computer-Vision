import numpy as np
from matplotlib import pyplot as plt
from homography import fit_homography, homography_transform

def p3():
    # code for Task 3
    # 1. load points X from task3/

    # 2. fit a transformation y=Sx+t

    # 3. transform the points
    
    # 4. plot the original points and transformed points
    for case_num in [1, 2]:
        data = np.load(f'task3/points_case_{case_num}.npy') #
        x = data[:, :2]
        y_target = data[:, 2:] 
        N = x.shape[0]
        A = np.hstack([x, np.ones((N, 1))])
        
        M, _, _, _ = np.linalg.lstsq(A, y_target, rcond=None)
        
        S = M[:2, :].T
        t = M[2, :].reshape(2, 1)

        y_pred = x @ S.T + t.T

        plt.figure()
        plt.scatter(x[:, 0], x[:, 1], 1, label='Original [xi, yi]')
        plt.scatter(y_target[:, 0], y_target[:, 1], 1, label="Target [xi', yi']")
        plt.scatter(y_pred[:, 0], y_pred[:, 1], 1, label='Transformed S[xi, yi] + t')
        
        plt.legend()
        plt.title(f'Affine Transform: Case {case_num}')
        plt.savefig(f'Report_3.2_case_{case_num}.png')
        plt.close()
        

def p4():
    # code for Task 4

    pass

if __name__ == "__main__":
    # Task 3
    p3()

    # Task 4
    p4()