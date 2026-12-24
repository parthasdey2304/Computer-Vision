# loading the image into OpenCV
import cv2

# loading the image
image = cv2.imread("image.png")

# checking if the image has been loaded properly or not
if image is not None:
    print("Image loaded successfully.")
else:
    print("Error could not load image!")