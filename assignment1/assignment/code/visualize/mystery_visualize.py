#!/usr/bin/python

import os
import numpy as np
import matplotlib.pyplot as plt
import cv2
import pdb


def colormapArray(X, colors):
    """
    Basically plt.imsave but return a matrix instead

    Given:
        a HxW matrix X
        a Nx3 color map of colors in [0,1] [R,G,B]
    Outputs:
        a HxW uint8 image using the given colormap. See the Bewares
    """

    return None


if __name__ == "__main__":
    colors = np.load("mysterydata/colors.npy")
    print(colors.shape)
    print(colors.dtype)
    data = np.load("mysterydata/mysterydata4.npy")

    corrected = np.log1p(np.load("mysterydata/mysterydata2.npy"))
    corrected_norm = (corrected - corrected.min()) / (corrected.max() - corrected.min())
    plt.imsave("vis2_channel0.png", corrected_norm[:, :, 0], cmap='plasma')
    plt.imsave("vis2_channel1.png", corrected_norm[:, :, 1], cmap='plasma')
    
    X = np.load("mysterydata/mysterydata3.npy")
    for i in range(9):
        plt.imsave("vis3_%d.png" % i, X[:,:,i])
    vmin = np.nanmin(X)
    vmax = np.nanmax(X)
    pdb.set_trace()
    # use n to next
    # l to list
    # q to exit
