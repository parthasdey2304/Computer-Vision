import cv2
import numpy as np
import os

# ==============================================================================
# OPENCV BASICS TUTORIAL FOR BEGINNERS
# This script covers the fundamental concepts of working with images in OpenCV:
# 1. Reading an image from the 'img/' folder
# 2. Understanding Image Properties (Shape, Data Type, Channels)
# 3. Accessing and Modifying Individual Pixels
# 4. Drawing Basic Shapes and Text on Images
# 5. Saving and Displaying Images
# ==============================================================================

def main():
    # Ensure the img/ directory exists
    img_dir = "img"
    if not os.path.exists(img_dir):
        os.makedirs(img_dir)
        print(f"Created directory: '{img_dir}'")

    image_path = os.path.join(img_dir, "sample.jpg")

    # If the sample image doesn't exist in img/, let's create a nice colorful test image
    if not os.path.exists(image_path):
        print(f"'{image_path}' not found. Generating a sample image...")
        # Create a 400x400 blank image with 3 color channels (Blue, Green, Red)
        # In NumPy, shape is (Height, Width, Channels) and data type is unsigned 8-bit integer (uint8)
        img = np.zeros((400, 400, 3), dtype=np.uint8)
        
        # Fill background with a light blue color (BGR: 255, 200, 100)
        img[:] = (255, 200, 100)
        
        # Save it to the img/ folder
        cv2.imwrite(image_path, img)
        print(f"Sample image saved at '{image_path}'\n")

    # ==========================================================================
    # 1. READING AN IMAGE
    # We use cv2.imread() to load an image from disk into memory as a NumPy array.
    # By default, OpenCV reads images in BGR (Blue, Green, Red) format, NOT RGB.
    # ==========================================================================
    print("--- Step 1: Reading an Image ---")
    image = cv2.imread(image_path)
    
    # Always check if the image was successfully loaded to prevent crashes
    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return
    
    print("Image loaded successfully!\n")

    # ==========================================================================
    # 2. UNDERSTANDING IMAGE PROPERTIES
    # An image in OpenCV is simply a multi-dimensional NumPy array.
    # - Shape: (Height, Width, Number of Channels)
    # - Data Type: uint8 (values range from 0 to 255)
    # ==========================================================================
    print("--- Step 2: Image Properties ---")
    height, width, channels = image.shape
    print(f"Height: {height} pixels")
    print(f"Width: {width} pixels")
    print(f"Channels: {channels} (Blue, Green, Red)")
    print(f"Data Type: {image.dtype}\n")

    # ==========================================================================
    # 3. ACCESSING AND MODIFYING PIXELS
    # Since the image is a NumPy array, we can access any pixel using its coordinates [y, x]
    # or [row, column]. Note that y is row (height) and x is column (width).
    # ==========================================================================
    print("--- Step 3: Accessing and Modifying Pixels ---")
    
    # Get the BGR color values at pixel location x=100, y=50
    # Remember the format is [Blue, Green, Red]
    b, g, r = image[50, 100]
    print(f"Color at pixel (X=100, Y=50) -> Blue: {b}, Green: {g}, Red: {r}")

    # Modify a region of pixels (e.g., make a 50x50 square at the top-left pure Red)
    # In BGR, Red is represented as (0, 0, 255)
    image[0:50, 0:50] = (0, 0, 255)
    print("Modified top-left 50x50 pixels to pure Red.\n")

    # ==========================================================================
    # 4. DRAWING SHAPES AND TEXT
    # OpenCV provides built-in functions to draw directly on images:
    # - cv2.line()
    # - cv2.rectangle()
    # - cv2.circle()
    # - cv2.putText()
    # ==========================================================================
    print("--- Step 4: Drawing Shapes and Text ---")
    
    # Draw a green rectangle: cv2.rectangle(img, start_point, end_point, color, thickness)
    # Color is in BGR: Green is (0, 255, 0). Thickness = 2 (-1 would fill it solid).
    cv2.rectangle(image, (100, 100), (300, 250), (0, 255, 0), 3)
    
    # Draw a blue circle: cv2.circle(img, center, radius, color, thickness)
    cv2.circle(image, (200, 175), 40, (255, 0, 0), -1) # Filled circle
    
    # Put text on the image: cv2.putText(img, text, origin, font, scale, color, thickness, lineType)
    cv2.putText(image, "OpenCV Basics", (70, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2, cv2.LINE_AA)
    
    print("Drew a rectangle, circle, and text onto the image.\n")

    # ==========================================================================
    # 5. SAVING THE RESULT
    # We use cv2.imwrite() to save our modified NumPy array back to disk as an image file.
    # ==========================================================================
    print("--- Step 5: Saving the Output ---")
    output_path = os.path.join(img_dir, "output_basic_result.jpg")
    cv2.imwrite(output_path, image)
    print(f"Final processed image saved successfully to '{output_path}'!")
    print("\nAll beginner basics demonstrated successfully from scratch!")

if __name__ == "__main__":
    main()
