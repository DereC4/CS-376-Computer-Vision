import numpy as np
import utils


def find_projection(pts2d, pts3d):
    """
    Computes camera projection matrix M that goes from world 3D coordinates
    to 2D image coordinates.

    [u v 1]^T === M [x y z 1]^T

    Where (u,v) are the 2D image coordinates and (x,y,z) are the world 3D
    coordinates

    Inputs:
    - pts2d: Numpy array of shape (N,2) giving 2D image coordinates
    - pts3d: Numpy array of shape (N,3) giving 3D world coordinates

    Returns:
    - M: Numpy array of shape (3,4)

    """
    M = None
    ###########################################################################
    # TODO: Your code here                                                    #
    ###########################################################################
    N = pts2d.shape[0]
    A = np.zeros((2 * N, 12))
    
    for i in range(N):
        u, v = pts2d[i]
        X, Y, Z = pts3d[i]
        
        X_homo = [X, Y, Z, 1]
        
        A[2*i] = np.array([0, 0, 0, 0, 
                           -X_homo[0], -X_homo[1], -X_homo[2], -X_homo[3], 
                           v*X_homo[0], v*X_homo[1], v*X_homo[2], v*X_homo[3]])
        
        A[2*i+1] = np.array([X_homo[0], X_homo[1], X_homo[2], X_homo[3], 
                             0, 0, 0, 0, 
                             -u*X_homo[0], -u*X_homo[1], -u*X_homo[2], -u*X_homo[3]])

    U, S, Vt = np.linalg.svd(A)
    
    M = Vt[-1].reshape(3, 4)
    print("Matrix M:\n", M)
    ###########################################################################
    #                             END OF YOUR CODE                            #
    ###########################################################################
    
    return M

def compute_distance(pts2d, pts3d):
    """
    use find_projection to find matrix M, then use M to compute the average 
    distance in the image plane (i.e., pixel locations) 
    between the homogeneous points M X_i and 2D image coordinates p_i

    Inputs:
    - pts2d: Numpy array of shape (N,2) giving 2D image coordinates
    - pts3d: Numpy array of shape (N,3) giving 3D world coordinates

    Returns:
    - float: a average distance you calculated (threshold is 0.01)

    """
    distance = None
    ###########################################################################
    # TODO: Your code here                                                    #
    ###########################################################################
    
    # use util class 
    M = find_projection(pts2d, pts3d)
    
    pts3d_homo = utils.homogenize(pts3d)
    
    projected_pts_homo = (M @ pts3d_homo.T).T
    
    projected_pts_2d = utils.dehomogenize(projected_pts_homo)
    
    distances = np.linalg.norm(projected_pts_2d - pts2d, axis=1)
    distance = np.mean(distances)
    ###########################################################################
    #                             END OF YOUR CODE                            #
    ###########################################################################
    return distance

if __name__ == '__main__':
    pts2d = np.loadtxt("task1/pts2d.txt")
    pts3d = np.loadtxt("task1/pts3d.txt")
   
    foundDistance = compute_distance(pts2d, pts3d)
    print("Distance: %f" % foundDistance)
