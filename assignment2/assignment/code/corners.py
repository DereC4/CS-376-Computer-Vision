import os

import numpy as np
import scipy.ndimage
import matplotlib.pyplot as plt
# Use scipy.ndimage.convolve() for convolution.
# Use zero padding (Set mode = 'constant'). Refer docs for further info.

from common import read_img, save_img


def corner_score(image, u=5, v=5, window_size=(5, 5)):
    """
    Given an input image, x_offset, y_offset, and window_size,
    return the function E(u,v) for window size W
    corner detector score for that pixel.
    Use zero-padding to handle window values outside of the image.

    Input- image: H x W
           u: a scalar for x offset
           v: a scalar for y offset
           window_size: a tuple for window size

    Output- results: a image of size H x W
    """
    output = None
    
    # score = shifted pixels - origina pixels ) ^2
    # shift the image 
    shifted = scipy.ndimage.shift(image, (-v, -u), mode="constant", cval = 0)
    # (I(x+u, y+v) - I(x,y))^2
    diff_sq = (image - shifted) ** 2
    kernel = np.ones(window_size)

    # this sums using convolution
    # convolution will multiply the matrix element wise, then sum every element
    output = scipy.ndimage.convolve(diff_sq, kernel, mode='constant', cval=0)
    return output


def harris_detector(image, window_size=(5, 5)):
    """
    Given an input image, calculate the Harris Detector score for all pixels
    You can use same-padding for intensity (or 0-padding for derivatives)
    to handle window values outside of the image.

    Input- image: H x W
    Output- results: a image of size H x W
    """
    # compute the derivatives
    Ix = None
    Iy = None

    Ixx = None
    Iyy = None
    Ixy = None

    # For each image location, construct the structure tensor and calculate
    # the Harris response
    # We don't look at a single pixel in isolation; we look at a window around it. We compute the "Second Moment Matrix" or "Structure Tensor" $M$ for every pixel.$$M = \sum_{\text{window}} \begin{bmatrix} I_x^2 & I_x I_y \\ I_x I_y & I_y^2 \end{bmatrix}$$
    # more notes
    # Why sum? Summing averages out noise and gives us the dominant direction in that patch.
    # Gaussian Weighting: "switch out summing over the window... to summing over the window with a Gaussian weight". This means instead of a simple sum, we apply a Gaussian Blur to the products $I_x^2$, $I_y^2$, and $I_x I_y$.
    response = None
    kx = np.array([[1., 0., -1.]])
    ky = np.array([[1.], [0.], [-1.]])
    Ix = scipy.ndimage.convolve(image, kx, mode='constant', cval=0)
    Iy = scipy.ndimage.convolve(image, ky, mode='constant', cval=0)
    Ixx = Ix ** 2
    Iyy = Iy ** 2
    Ixy = Ix * Iy
    sigma = window_size[0] / 6.0
    Mxx = scipy.ndimage.gaussian_filter(Ixx, sigma, mode='constant', cval=0)
    Myy = scipy.ndimage.gaussian_filter(Iyy, sigma, mode='constant', cval=0)
    Mxy = scipy.ndimage.gaussian_filter(Ixy, sigma, mode='constant', cval=0)
    k = 0.04

    det_M = (Mxx * Myy) - (Mxy ** 2)
    trace_M = Mxx + Myy

    response = det_M - k * (trace_M ** 2)


    return response


def main():
    img = read_img('./grace_hopper.png')

    # Feature Detection
    if not os.path.exists("./feature_detection"):
        os.makedirs("./feature_detection")

    # -- TODO Task 5: Corner Score --
    # (a): Complete corner_score()

    # (b)
    # Define offsets and window size and calulcate corner score
    u, v = 0, 5
    W = (5, 5)

    score = corner_score(img, u, v, W)
    save_img(score, "./feature_detection/corner_score.png")

    # Computing the corner scores for various u, v values.
    score = corner_score(img, 0, 5, W)
    save_img(score, "./feature_detection/corner_score05.png")

    score = corner_score(img, 0, -5, W)
    save_img(score, "./feature_detection/corner_score0-5.png")

    score = corner_score(img, 5, 0, W)
    save_img(score, "./feature_detection/corner_score50.png")

    score = corner_score(img, -5, 0, W)
    save_img(score, "./feature_detection/corner_score-50.png")

    # (c): No Code

    # -- TODO Task 6: Harris Corner Detector --
    # (a): Complete harris_detector()

    # (b)
    harris_corners = harris_detector(img)   
    save_img(harris_corners, "./feature_detection/harris_response.png")
    plt.figure(figsize=(8, 6))
    plt.imshow(harris_corners, cmap='viridis') 
    plt.show()

if __name__ == "__main__":
    main()
