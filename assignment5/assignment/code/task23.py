from utils import dehomogenize, homogenize, draw_epipolar, visualize_pcd
import numpy as np
import cv2
import pdb
import os


def find_fundamental_matrix(shape, pts1, pts2):
    """
    Computes Fundamental Matrix F that relates points in two images by the:

        [u' v' 1] F [u v 1]^T = 0
        or
        l = F [u v 1]^T  -- the epipolar line for point [u v] in image 2
        [u' v' 1] F = l'   -- the epipolar line for point [u' v'] in image 1

    Where (u,v) and (u',v') are the 2D image coordinates of the left and
    the right images respectively.

    Inputs:
    - shape: Tuple containing shape of img1
    - pts1: Numpy array of shape (N,2) giving image coordinates in img1
    - pts2: Numpy array of shape (N,2) giving image coordinates in img2

    Returns:
    - F: Numpy array of shape (3,3) giving the fundamental matrix F
    """

    #This will give you an answer you can compare with
    #Your answer should be close once you've divided by the last entry
    FOpenCV, _ = cv2.findFundamentalMat(pts1, pts2, cv2.FM_8POINT)

    h, w = shape
    s = np.sqrt(h**2 + w**2)
    T = np.array([
        [1/s, 0,   -w/(2*s)],
        [0,   1/s, -h/(2*s)],
        [0,   0,   1]
    ])

    pts1_homo = homogenize(pts1)
    pts2_homo = homogenize(pts2)
    
    pts1_norm = (T @ pts1_homo.T).T
    pts2_norm = (T @ pts2_homo.T).T

    N = pts1.shape[0]
    U = np.zeros((N, 9))
    for i in range(N):
        u, v, _ = pts1_norm[i]
        u_prime, v_prime, _ = pts2_norm[i]
        U[i] = [u_prime*u, u_prime*v, u_prime, v_prime*u, v_prime*v, v_prime, u, v, 1]

    _, _, Vt = np.linalg.svd(U)
    F_init = Vt[-1].reshape(3, 3)

    U_f, S_f, Vt_f = np.linalg.svd(F_init)
    F_rank2 = U_f @ np.diag(S_f) @ Vt_f

    F = T.T @ F_rank2 @ T

    # F = np.eye(3)
    return F


def compute_epipoles(F):
    """
    Given a Fundamental Matrix F, return the epipoles represented in
    homogeneous coordinates.

    Check: e2@F and F@e1 should be close to [0,0,0]

    Inputs:
    - F: the fundamental matrix

    Return:
    - e1: the epipole for image 1 in homogeneous coordinates
    - e2: the epipole for image 2 in homogeneous coordinates
    """
    ###########################################################################
    # TODO: Your code here                                                    #
    ###########################################################################
    _, _, Vt1 = np.linalg.svd(F)
    e1 = Vt1[-1]
    
    _, _, Vt2 = np.linalg.svd(F.T)
    e2 = Vt2[-1]
    ###########################################################################
    #                             END OF YOUR CODE                            #
    ###########################################################################

    return e1, e2


def find_triangulation(K1, K2, F, pts1, pts2):
    """
    Extracts 3D points from 2D points and camera matrices. Let X be a
    point in 3D in homogeneous coordinates. For two cameras, we have

        p1 === M1 X
        p2 === M2 X

    Triangulation is to solve for X given p1, p2, M1, M2.

    Inputs:
    - K1: Numpy array of shape (3,3) giving camera instrinsic matrix for img1
    - K2: Numpy array of shape (3,3) giving camera instrinsic matrix for img2
    - F: Numpy array of shape (3,3) giving the fundamental matrix F
    - pts1: Numpy array of shape (N,2) giving image coordinates in img1
    - pts2: Numpy array of shape (N,2) giving image coordinates in img2

    Returns:
    - pcd: Numpy array of shape (N,4) giving the homogeneous 3D point cloud
      data
    """
    pcd = None
    ###########################################################################
    # TODO: Your code here                                                    #
    ###########################################################################
    E = K2.T @ F @ K1
    print("testtesttest:\n", E)

    R1, R2, t = cv2.decomposeEssentialMat(E)
    M1 = K1 @ np.hstack((np.eye(3), np.zeros((3, 1))))
    
    M2s = [
        K2 @ np.hstack((R1, t)),
        K2 @ np.hstack((R1, -t)),
        K2 @ np.hstack((R2, t)),
        K2 @ np.hstack((R2, -t))
    ]

    best_num_front = -1
    best_pcd = None

    for M2 in M2s:
        X_homo = cv2.triangulatePoints(M1, M2, pts1.T, pts2.T)
        X_homo /= X_homo[3]
        w1 = (M1 @ X_homo)[2]
        w2 = (M2 @ X_homo)[2]
        num_front = np.sum((w1 > 0) & (w2 > 0))
        if num_front > best_num_front:
            best_num_front = num_front
            best_pcd = X_homo.T 
            
    pcd = best_pcd
    ###########################################################################
    #                             END OF YOUR CODE                            #
    ###########################################################################
    return pcd


if __name__ == '__main__':

    # You can run it on one or all the examples
    names = os.listdir("task23")
    output = "results/"

    if not os.path.exists(output):
        os.mkdir(output)

    for name in names:
        print(name)

        # load the information
        img1 = cv2.imread(os.path.join("task23", name, "im1.png"))
        img1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
        img2 = cv2.imread(os.path.join("task23", name, "im2.png"))
        img2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
        data = np.load(os.path.join("task23", name, "data.npz"))
        pts1 = data['pts1'].astype(float)
        pts2 = data['pts2'].astype(float)
        K1 = data['K1']
        K2 = data['K2']
        shape = img1.shape

        # compute F
        F = find_fundamental_matrix(shape, pts1, pts2)
        # compute the epipoles
        e1, e2 = compute_epipoles(F)
        print(e1, e2)
        #to get the real coordinates, divide by the last entry
        print(e1[:2]/e1[-1], e2[:2]/e2[-1])

        outname = os.path.join(output, name + "_us.png")
        # If filename isn't provided or is None, this plt.shows().
        # If it's provided, it saves it
        draw_epipolar(img1, img2, F, pts1[::10, :], pts2[::10, :],
                      epi1=e1, epi2=e2, filename=outname)

        if 1:
            #you can turn this on or off
            pcd = find_triangulation(K1, K2, F, pts1, pts2)
            visualize_pcd(pcd.T,
                          filename=os.path.join(output, name + "_rec.png"))


