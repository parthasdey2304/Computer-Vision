# loading the image into OpenCV and showing the image on the screen
import cv2

# loading the image
image = cv2.imread("image.png")

# checking if the image has been loaded properly into OpenCV or not
if image is not None:
    # showing the image using imshow() function
    cv2.imshow("Image", image)

    # waiting for key response from 0 ms
    cv2.waitKey(0)

    # destroy all the windows of images that are open
    cv2.destroyAllWindows()
else:
    print("Error: Could not load the image!")