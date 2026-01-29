#!/usr/bin/python

import os
import numpy as np
import matplotlib.pyplot as plt
import cv2
import pdb

if __name__ == "__main__":
    indoor = cv2.imread("indoor.png")
    outdoor = cv2.imread("outdoor.png")