import cv2
import os

def prepare_submission_images(img_path, output_name):
    img = cv2.imread(img_path)
    
    if img is None:
        return

    h, w = img.shape[:2]
    if w < h:
        new_w = 256
        new_h = int(h * (256 / w))
    else:
        new_h = 256
        new_w = int(w * (256 / h))
    
    scaled_img = cv2.resize(img, (new_w, new_h))

    start_y = new_h // 2 - 128
    start_x = new_w // 2 - 128
    
    final_crop = scaled_img[start_y:start_y+256, start_x:start_x+256]
    
    cv2.imwrite(output_name, final_crop)

prepare_submission_images('img1.jpg', 'im1.jpg')
prepare_submission_images('img2.jpg', 'im2.jpg')

