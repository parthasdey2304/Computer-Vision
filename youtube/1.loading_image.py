# loading the image into OpenCV

import cv2

image = cv2.imread("image.png")

if image is not None:
    print("Image loaded successfully.")
else:
    print("Error could not load image!")