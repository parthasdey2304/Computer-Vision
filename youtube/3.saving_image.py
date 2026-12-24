import cv2

image = cv2.imread("image.png")

if image is not None:
    output = cv2.imwrite("output.png", image)

    if output:
        print("Image got saved as 'output.png'.")
    else:
        print("Error: Could not save the image.")
else:
    print("Error: Could not load the image.")