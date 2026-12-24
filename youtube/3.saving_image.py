# loading image into OpenCV to use the imwrite() function to save the image into 'output.png' file
import cv2

# loading the image
image = cv2.imread("image.png")

# checking if the image has been loaded properly into OpenCV or not
if image is not None:
    # using imwrite() function to store a new image 'output.png'
    output = cv2.imwrite("output.png", image)

    # checking if the output file has been made or not.
    if output:
        print("Image got saved as 'output.png'.")
    else:
        print("Error: Could not save the image.")
else:
    print("Error: Could not load the image.")