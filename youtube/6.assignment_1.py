# Assignment 1 :
# 1. Load an image
# 2. Convert the image to grayscale
# 3. Show the image
# 4. Store the converted grayscale image

import cv2

# loading the image
image = cv2.imread("image.png")

if image is not None:
    # converting the image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # checking if the grayscale conversion was proper or not
    if gray:
        # saving the converted grayscale image
        cv2.imwrite("GrayScale.png", gray)

        # showing the grayscale image
        cv2.imshow("GrayScale Image", gray)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("Error: Could not convert the image to GrayScale")

else:
    print("Error: Could not load the image.")