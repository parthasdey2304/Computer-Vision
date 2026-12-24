import cv2

image = cv2.imread("image.png")

if image is not None:
    height, width, channel = image.shape
    print(f"Height : {height}\nWidth : {width}\nChannel : {channel}")
else:
    print("Error: Could not load the image.")