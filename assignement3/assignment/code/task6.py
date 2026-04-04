"""
Task6 Code
"""
import numpy as np
import common 
from common import save_img, read_img
from homography import fit_homography, homography_transform, RANSAC_fit_homography
import os
import cv2

def compute_distance(desc1, desc2):
    '''
    Calculates L2 distance between 2 binary descriptor vectors.
        
    Input - desc1: Descriptor vector of shape (N,F)
            desc2: Descriptor vector of shape (M,F)
    
    Output - dist: a (N,M) L2 distance matrix where dist(i,j)
             is the squared Euclidean distance between row i of 
             desc1 and desc2. You may want to use the distance
             calculation trick
             ||x - y||^2 = ||x||^2 + ||y||^2 - 2x^T y
    '''
    dist = None
    x_sq = np.sum(desc1**2, axis=1, keepdims=True)
    y_sq = np.sum(desc2**2, axis=1)
    # remember l2 distance is just the basic distance taught in school
    # sum of squares
    
    xy = desc1 @ desc2.T
    dist = x_sq + y_sq - 2 * xy
    
    return dist

def find_matches(desc1, desc2, ratioThreshold):
    '''
    Calculates the matches between the two sets of keypoint
    descriptors based on distance and ratio test.
    
    Input - desc1: Descriptor vector of shape (N,F)
            desc2: Descriptor vector of shape (M,F)
            ratioThreshhold : maximum acceptable distance ratio between 2
                              nearest matches 
    
    Output - matches: a list of indices (i,j) 1 <= i <= N, 1 <= j <= M giving
             the matches between desc1 and desc2.
             
             This should be of size (K,2) where K is the number of 
             matches and the row [ii,jj] should appear if desc1[ii,:] and 
             desc2[jj,:] match.
    '''
    matches = []
    
    dist = compute_distance(desc1, desc2)
    
    sorted_indices = np.argsort(dist, axis=1)
    
    N = desc1.shape[0]
    for i in range(N):
        best_match_idx = sorted_indices[i, 0]
        second_best_idx = sorted_indices[i, 1]
        
        best_dist = dist[i, best_match_idx]
        second_best_dist = dist[i, second_best_idx]
        
        if second_best_dist > 0:
            ratio = best_dist / second_best_dist
            
            if ratio < ratioThreshold:
                matches.append([i, best_match_idx])
                
    return np.array(matches)

def draw_matches(img1, img2, kp1, kp2, matches):
    '''
    Creates an output image where the two source images stacked vertically
    connecting matching keypoints with a line. 
        
    Input - img1: Input image 1 of shape (H1,W1,3)
            img2: Input image 2 of shape (H2,W2,3)
            kp1: Keypoint matrix for image 1 of shape (N,4)
            kp2: Keypoint matrix for image 2 of shape (M,4)
            matches: List of matching pairs indices between the 2 sets of 
                     keypoints (K,2)
    
    Output - Image where 2 input images stacked vertically with lines joining 
             the matched keypoints
    Hint: see cv2.line
    '''
    H1, W1 = img1.shape[:2]
    H2, W2 = img2.shape[:2]
    
    W_max = max(W1, W2)
    output = np.zeros((H1 + H2, W_max, 3), dtype=img1.dtype)
    
    #  paste images
    output[0:H1, 0:W1] = img1
    output[H1:H1+H2, 0:W2] = img2
    
    # Draw the lines
    for idx1, idx2 in matches:
        # Extract x and y coordinates 
        x1, y1 = int(kp1[idx1, 0]), int(kp1[idx1, 1])
        
        x2, y2 = int(kp2[idx2, 0]), int(kp2[idx2, 1] + H1)
        
        cv2.line(output, (x1, y1), (x2, y2), (0, 255, 0), 1)
        
    return output


def warp_and_combine(img1, img2, H):
    '''
    You may want to write a function that merges the two images together given
    the two images and a homography: once you have the homography you do not
    need the correspondences; you just need the homography.
    Writing a function like this is entirely optional, but may reduce the chance
    of having a bug where your homography estimation and warping code have odd
    interactions.
    
    Input - img1: Input image 1 of shape (H1,W1,3)
            img2: Input image 2 of shape (H2,W2,3)
            H: homography mapping betwen them
    Output - V: stitched image of size (?,?,3); unknown since it depends on H
    '''
    h1, w1 = img1.shape[:2]
    h2, w2 = img2.shape[:2]
    
    corners1 = np.array([[0,0], [0,h1], [w1,h1], [w1,0]], dtype=np.float32).reshape(-1,1,2)
    warped_corners1 = cv2.perspectiveTransform(corners1, H)
    corners2 = np.array([[0,0], [0,h2], [w2,h2], [w2,0]], dtype=np.float32).reshape(-1,1,2)
    
    all_corners = np.concatenate((warped_corners1, corners2), axis=0)
    [xmin, ymin] = all_corners.min(axis=0).ravel() - 0.5
    [xmax, ymax] = all_corners.max(axis=0).ravel() + 0.5
    
    T = np.array([[1, 0, -xmin], [0, 1, -ymin], [0, 0, 1]])
    
    out_size = (int(xmax - xmin), int(ymax - ymin))
    stitched = cv2.warpPerspective(img1, T @ H, out_size)
    
    tx, ty = int(-xmin), int(-ymin)
    mask = np.any(img2 > 0, axis=2)
    stitched[ty:ty+h2, tx:tx+w2][mask] = img2[mask]
    return stitched


def make_warped(img1, img2):
    '''
    Take two images and return an image, putting together the full pipeline.
    You should return an image of the panorama put together.
    
    Input - img1: Input image 1 of shape (H1,W1,3)
            img2: Input image 1 of shape (H2,W2,3)
    
    Output - Final stitched image
    Be careful about:
    a) The final image size 
    b) Writing code so that you first estimate H and then merge images with H.
    The system can fail to work due to either failing to find the homography or
    failing to merge things correctly.
    '''
    kp1, desc1 = common.get_AKAZE(img1)
    kp2, desc2 = common.get_AKAZE(img2)
    
    matches = find_matches(desc1, desc2, ratioThreshold=0.75)
    
    XY = common.get_match_points(kp1, kp2, matches)
    H = RANSAC_fit_homography(XY, eps=1, nIters=1000)
    
    return warp_and_combine(img1, img2, H)


if __name__ == "__main__":
    to_stitch = 'eynsham'
    I1 = read_img(os.path.join('task6',to_stitch,'p1.jpg'))
    I2 = read_img(os.path.join('task6',to_stitch,'p2.jpg'))
    kp1, desc1 = common.get_AKAZE(I1)
    kp2, desc2 = common.get_AKAZE(I2)
    
    matches = find_matches(desc1, desc2, ratioThreshold=0.75)
    
    match_image = draw_matches(I1, I2, kp1, kp2, matches)
    
    save_img(match_image, f"Report_6.1_matches_{to_stitch}.jpg")
    
    
    #Possible starter code; you might want to loop over the task 6 images
    to_stitch = 'lowetag'
    I1 = read_img(os.path.join('task6',to_stitch,'p1.jpg'))
    I2 = read_img(os.path.join('task6',to_stitch,'p2.jpg'))
    res = make_warped(I1,I2)
    save_img(res,"result_"+to_stitch+".jpg")
    
    pairs = ['eynsham', 'mertonchapel']
    
    for i, folder in enumerate(pairs):
        p1_path = os.path.join('task6', folder, 'p1.jpg')
        p2_path = os.path.join('task6', folder, 'p2.jpg')
        
        I1 = read_img(p1_path)
        I2 = read_img(p2_path)
        
        res = make_warped(I1, I2)
        
        save_name = f"mypanorama{i+1}.jpg"
        save_img(res, save_name)
    
    
