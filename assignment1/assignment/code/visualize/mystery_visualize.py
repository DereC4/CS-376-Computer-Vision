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
    
    # ok so we want to convert grayscale img 0 or 1 vals, into a RGB image
    # using a custom colormap
    # return that rgb array
    N = colors.shape[0]
    # X * (N - 1) gives values in [0, N-1]
    # We want to convert X values into color indices from 0 to N - 1
    # N is colors available
    # Multiplying X by N-1 gives us the lookup of the color at said index
    
    indices = np.clip(X * (N - 1), 0, N - 1).astype(np.int32)
    rgb = colors[indices] 
    # fancy indexing used to lookup rgb color for each index
    # we then multiply by 255 to convert from 0, 1 range to 0, 255 byte range
    # 255 values fit in 8 bits
    rgb_uint8 = (rgb * 255).astype(np.uint8)
    
    return rgb_uint8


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
    X_fixed = np.nan_to_num(X, nan=vmin)
    X_norm = (X_fixed - vmin) / (vmax - vmin)
    plt.imsave("vis3_channel0.png", X_norm[:, :, 0], cmap='gray')
    plt.imsave("vis3_channel1.png", X_norm[:, :, 1], cmap='gray')
    
    # using nanmin gets valid numbers that map non NAN pixels to colors

    data4 = np.load("mysterydata/mysterydata4.npy")
    for i in range(9):
        channel = data4[:, :, i]
        c_min, c_max = np.nanmin(channel), np.nanmax(channel)
        if c_max > c_min:
            channel_norm = (channel - c_min) / (c_max - c_min)
        else:
            channel_norm = np.zeros_like(channel)
        channel_norm = np.nan_to_num(channel_norm, nan=0.0)
        colored_img = colormapArray(channel_norm, colors)
        plt.imsave(f"vis4_channel_{i}.png", colored_img)
    
    pdb.set_trace()
    # use n to next
    # l to list
    # q to exit
