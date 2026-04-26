"""
Task 7 Code
"""
import numpy as np
import common 
from common import save_img, read_img
from homography import homography_transform, RANSAC_fit_homography
import cv2
import os
from task6 import find_matches

def task7_warp_and_combine(img1, img2, H):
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
                but make sure in V, for pixels covered by both img1 and warped img2,
                you see only img2
    '''
    h_s, w_s = img1.shape[:2]
    h_t, w_t = img2.shape[:2]
    
    transfer_corners = np.array([
        [0, 0],
        [w_t - 1, 0],
        [w_t - 1, h_t - 1],
        [0, h_t - 1]
    ], dtype=np.float32).reshape(-1, 1, 2)
    
    warped_transfer = cv2.warpPerspective(img2, H, (w_s, h_s))
    
    mask = np.any(warped_transfer > 0, axis=2)
    
    V = img1.copy()
    V[mask] = warped_transfer[mask]
    
    return V

def improve_image(scene, template, transfer):
    '''
    Detect template image in the scene image and replace it with transfer image.

    Input - scene: image (H,W,3)
            template: image (K,K,3)
            transfer: image (L,L,3)
    Output - augment: the image with 
    
    Hints:
    a) You may assume that the template and transfer are both squares.
    b) This will work better if you find a nearest neighbor for every template
       keypoint as opposed to the opposite, but be careful about directions of the
       estimated homography and warping!
    '''
    kp_s, desc_s = common.get_AKAZE(scene)
    kp_t, desc_t = common.get_AKAZE(template)
    
    matches = find_matches(desc_t, desc_s, ratioThreshold=0.7)
    
    XY = common.get_match_points(kp_t, kp_s, matches)
    H = RANSAC_fit_homography(XY, eps=1.0, nIters=1000)
    
    augment = task7_warp_and_combine(scene, transfer, H)
    
    return augment

if __name__ == "__main__":
    # Task 7
    p_f = os.path.join('task7', 'scenes', 'florence')
    p_s = os.path.join('task7', 'seals')

    scene_img = read_img(os.path.join(p_f, 'scene.jpg'))
    template_img = read_img(os.path.join(p_f, 'template.png'))
    transfer_img = read_img(os.path.join(p_s, 'ut.png'))
    
    result = improve_image(scene_img, template_img, transfer_img)
    save_img(result, 'task7_augmented_result.jpg')