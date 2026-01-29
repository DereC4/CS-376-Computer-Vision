#!/usr/bin/python

import os
import numpy as np
import matplotlib.pyplot as plt
import cv2
import pdb

if __name__ == "__main__":
    indoor = cv2.imread("indoor.png")
    outdoor = cv2.imread("outdoor.png")
    indoor_rgb = cv2.cvtColor(indoor, cv2.COLOR_BGR2RGB)
    outdoor_rgb = cv2.cvtColor(outdoor, cv2.COLOR_BGR2RGB)

    # 4.1
    
    plt.figure(figsize=(15, 10))
    
    plt.subplot(2, 3, 1)
    plt.imshow(indoor_rgb[:,:,0], cmap='gray')
    plt.title("Indoor Red Channel")
    plt.axis('off')
    
    plt.subplot(2, 3, 2)
    plt.imshow(indoor_rgb[:,:,1], cmap='gray')
    plt.title("Indoor Green Channel")
    plt.axis('off')
    
    plt.subplot(2, 3, 3)
    plt.imshow(indoor_rgb[:,:,2], cmap='gray')
    plt.title("Indoor Blue Channel")
    plt.axis('off')
    
    plt.subplot(2, 3, 4)
    plt.imshow(outdoor_rgb[:,:,0], cmap='gray')
    plt.title("Outdoor Red Channel")
    plt.axis('off')
    
    plt.subplot(2, 3, 5)
    plt.imshow(outdoor_rgb[:,:,1], cmap='gray')
    plt.title("Outdoor Green Channel")
    plt.axis('off')
    
    plt.subplot(2, 3, 6)
    plt.imshow(outdoor_rgb[:,:,2], cmap='gray')
    plt.title("Outdoor Blue Channel")
    plt.axis('off')
    
    plt.tight_layout()
    plt.savefig('rgb_channels.png')
    plt.show()

    plt.figure(figsize=(15, 10))
    
    # 4.2
    indoor_lab = cv2.cvtColor(indoor, cv2.COLOR_BGR2LAB)
    outdoor_lab = cv2.cvtColor(outdoor, cv2.COLOR_BGR2LAB)
    # rows, cols, index
    plt.subplot(2, 3, 1)
    plt.imshow(indoor_lab[:,:,0], cmap='gray')
    plt.title("Indoor L Channel (Lightness)")
    plt.axis('off')
    
    plt.subplot(2, 3, 2)
    plt.imshow(indoor_lab[:,:,1], cmap='gray')
    plt.title("Indoor A Channel (Green-Red)")
    plt.axis('off')
    
    plt.subplot(2, 3, 3)
    plt.imshow(indoor_lab[:,:,2], cmap='gray')
    plt.title("Indoor B Channel (Blue-Yellow)")
    plt.axis('off')
    
    plt.subplot(2, 3, 4)
    plt.imshow(outdoor_lab[:,:,0], cmap='gray')
    plt.title("Outdoor L Channel (Lightness)")
    plt.axis('off')
    
    plt.subplot(2, 3, 5)
    plt.imshow(outdoor_lab[:,:,1], cmap='gray')
    plt.title("Outdoor A Channel (Green-Red)")
    plt.axis('off')
    
    plt.subplot(2, 3, 6)
    plt.imshow(outdoor_lab[:,:,2], cmap='gray')
    plt.title("Outdoor B Channel (Blue-Yellow)")
    plt.axis('off')

    plt.tight_layout()
    plt.savefig('lab_channels.png')
    plt.show()
    