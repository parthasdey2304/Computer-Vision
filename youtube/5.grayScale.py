# load image in OpenCV to convert the image to grayscale and show it
import cv2

# loading the image
image = cv2.imread("image.png")

# checking if the image has been loaded properly into OpenCV or not
if image is not None:
    # converting the image to grayscale using the cvtColor() function with the COLOR_BGR2GRAY attribute
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # showing the grayscale image on the screen
    if gray:
        cv2.imshow("GrayScale Image.", gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Error: Could not convert the image to grayscale.")
else:
    print("Error: Could not load the image.")