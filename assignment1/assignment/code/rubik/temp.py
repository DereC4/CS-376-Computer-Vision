import matplotlib.pyplot as plt
import cv2

im1 = cv2.cvtColor(cv2.imread("im1.jpg"), cv2.COLOR_BGR2RGB)
im2 = cv2.cvtColor(cv2.imread("im2.jpg"), cv2.COLOR_BGR2RGB)
plt.imshow(im1)
plt.show()
plt.imshow(im2)
plt.show()