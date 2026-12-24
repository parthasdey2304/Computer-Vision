# load image in OpenCV to get the shape of the image that gets the height, width and the channel
import cv2

# loading the image
image = cv2.imread("image.png")

# checking if the image has been loaded properly into OpenCV or not
if image is not None:
    # getting the height, width and channel out of the tuple from .shape property
    height, width, channel = image.shape

    # printing the data of the height, width and channel
    print(f"Height : {height}\nWidth : {width}\nChannel : {channel}")
else:
    print("Error: Could not load the image.")