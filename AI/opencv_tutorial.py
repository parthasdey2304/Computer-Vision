import cv2
import numpy as np
import os

# ==========================================
# Feature 1: Loading & Saving Images
# Professionals always check if an image loaded successfully 
# and use proper paths to avoid silent failures.
# ==========================================
def feature_1_load_and_save():
    print("--- 1. Loading & Saving Images ---")
    image_path = "sample.jpg"
    
    # Generate a sample image if it doesn't exist
    if not os.path.exists(image_path):
        print(f"Creating a temporary sample image at {image_path}...")
        img = np.zeros((300, 300, 3), dtype=np.uint8)
        cv2.putText(img, "OpenCV", (50, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
        cv2.imwrite(image_path, img)

    # Load image in color mode (BGR format by default in OpenCV)
    img = cv2.imread(image_path, cv2.IMREAD_COLOR)
    
    if img is None:
        print(f"Error: Could not load image from {image_path}")
        return None

    print(f"Image successfully loaded! Shape: {img.shape}")
    
    # Save the processed or copied image
    cv2.imwrite("output_saved.jpg", img)
    print("Image saved as 'output_saved.jpg'\n")
    return img

# ==========================================
# Feature 2: Color Space Conversions
# Converting BGR to Grayscale or HSV for processing
# ==========================================
def feature_2_color_space(img):
    print("--- 2. Color Space Conversions ---")
    # Convert from BGR (OpenCV default) to Grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Convert from BGR to HSV (Hue, Saturation, Value - great for color tracking)
    hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    print(f"Original shape: {img.shape}, Grayscale shape: {gray_img.shape}, HSV shape: {hsv_img.shape}")
    cv2.imwrite("output_grayscale.jpg", gray_img)
    print("Grayscale image saved as 'output_grayscale.jpg'\n")
    return gray_img

# ==========================================
# Feature 3: Image Resizing & Cropping
# Essential for preprocessing before feeding into ML models
# ==========================================
def feature_3_resize_and_crop(img):
    print("--- 3. Resizing & Cropping ---")
    
    # Resizing with a specific dimension (width, height)
    resized_img = cv2.resize(img, (150, 150))
    print(f"Resized shape: {resized_img.shape}")
    
    # Cropping using array slicing [startY:endX, startX:endX]
    # Let's crop the center of the image
    h, w, _ = img.shape
    start_h, end_h = int(h * 0.25), int(h * 0.75)
    start_w, end_w = int(w * 0.25), int(w * 0.75)
    
    cropped_img = img[start_h:end_h, start_w:end_w]
    print(f"Cropped shape: {cropped_img.shape}")
    
    cv2.imwrite("output_resized.jpg", resized_img)
    cv2.imwrite("output_cropped.jpg", cropped_img)
    print("Resized and cropped images saved.\n")

# ==========================================
# Feature 4: Image Filtering & Smoothing (Blurring)
# Used to remove noise and smooth out edges
# ==========================================
def feature_4_filtering(img):
    print("--- 4. Image Filtering & Smoothing ---")
    
    # Gaussian Blur (great for general noise reduction)
    # Kernel size must be positive and odd (e.g., 5, 5)
    blurred_img = cv2.GaussianBlur(img, (5, 5), 0)
    
    print("Applied Gaussian Blur.")
    cv2.imwrite("output_blurred.jpg", blurred_img)
    print("Blurred image saved as 'output_blurred.jpg'\n")
    return blurred_img

# ==========================================
# Feature 5: Edge Detection (Canny Edge Detection)
# One of the most popular feature extraction steps in CV
# ==========================================
def feature_5_edge_detection(gray_img):
    print("--- 5. Edge Detection (Canny) ---")
    
    # Apply Canny edge detection
    # Threshold1 and Threshold2 control the hysteresis procedure
    edges = cv2.Canny(gray_img, threshold1=100, threshold2=200)
    
    print("Edge detection completed.")
    cv2.imwrite("output_edges.jpg", edges)
    print("Edges image saved as 'output_edges.jpg'\n")

# ==========================================
# Main Execution Pipeline
# ==========================================
if __name__ == "__main__":
    print("Starting OpenCV Professional Tutorial Script...\n")
    
    # Run all 5 features sequentially
    img = feature_1_load_and_save()
    if img is not None:
        gray_img = feature_2_color_space(img)
        feature_3_resize_and_crop(img)
        blurred_img = feature_4_filtering(img)
        feature_5_edge_detection(gray_img)
        
        print("All 5 OpenCV features demonstrated successfully! Check the output images in your folder.")
