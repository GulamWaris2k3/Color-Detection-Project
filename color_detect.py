import cv2
import numpy as np
import argparse

def nothing(x):
    """
    Empty callback function required by OpenCV trackbars.
    """
    pass

# Global variables for image and hsv_image to be used in the mouse callback
image = None
hsv_image = None

def mouse_callback(event, x, y, flags, param):
    """
    Mouse callback function to get RGB and HSV values of a clicked pixel.
    """
    global image, hsv_image
    if event == cv2.EVENT_LBUTTONDOWN:
        # Get BGR values (OpenCV uses BGR instead of RGB by default)
        b, g, r = image[y, x]
        
        # Get HSV values
        h, s, v = hsv_image[y, x]
        
        # Print values to console
        print(f"Pixel at (X:{x}, Y:{y})")
        print(f"RGB: ({r}, {g}, {b}) | BGR: ({b}, {g}, {r})")
        print(f"HSV: ({h}, {s}, {v})")
        print("-" * 30)

def main():
    global image, hsv_image
    
    # 1. Parse command-line arguments
    parser = argparse.ArgumentParser(description="Color Detection using OpenCV")
    parser.add_argument("--image", default="sample.jpg", help="Path to the input image file")
    args = parser.parse_args()

    # 2. Load the image
    image_path = args.image
    image = cv2.imread(image_path)
    
    if image is None:
        print(f"Error: Could not load image at '{image_path}'. Please check the path.")
        return

    # Resize image if it's too large for a better UI experience
    max_dimension = 600
    height, width = image.shape[:2]
    if max(height, width) > max_dimension:
        scale = max_dimension / max(height, width)
        image = cv2.resize(image, (int(width * scale), int(height * scale)))

    # Convert the image to HSV color space
    # HSV (Hue, Saturation, Value) is better for color detection than RGB because
    # it separates color information (Hue) from lighting/intensity (Value).
    hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 3. Setup the Windows and Trackbars
    # Create a separate window for controls
    cv2.namedWindow("Controls", cv2.WINDOW_NORMAL)
    cv2.resizeWindow("Controls", 400, 250)

    # Trackbars for Lower HSV bounds 
    # Hue in OpenCV is 0-179, Saturation is 0-255, Value is 0-255
    cv2.createTrackbar("H Min", "Controls", 0, 179, nothing)
    cv2.createTrackbar("S Min", "Controls", 0, 255, nothing)
    cv2.createTrackbar("V Min", "Controls", 0, 255, nothing)

    # Trackbars for Upper HSV bounds
    cv2.createTrackbar("H Max", "Controls", 179, 179, nothing)
    cv2.createTrackbar("S Max", "Controls", 255, 255, nothing)
    cv2.createTrackbar("V Max", "Controls", 255, 255, nothing)

    # Setup the Original image window and its mouse callback
    cv2.namedWindow("Original")
    cv2.setMouseCallback("Original", mouse_callback)

    print("\n--- Color Detection Application Started ---")
    print("Instructions:")
    print("1. Left Click anywhere on the 'Original' image to see its exact RGB and HSV values in the console.")
    print("2. Use the trackbars in the 'Controls' window to adjust the HSV thresholds and isolate specific colors.")
    print("3. Press 'q' or 'ESC' on any image window to exit the application.\n")

    while True:
        # 4. Get current positions of trackbars
        h_min = cv2.getTrackbarPos("H Min", "Controls")
        s_min = cv2.getTrackbarPos("S Min", "Controls")
        v_min = cv2.getTrackbarPos("V Min", "Controls")

        h_max = cv2.getTrackbarPos("H Max", "Controls")
        s_max = cv2.getTrackbarPos("S Max", "Controls")
        v_max = cv2.getTrackbarPos("V Max", "Controls")

        # Create lower and upper bounds for masking
        lower_bound = np.array([h_min, s_min, v_min])
        upper_bound = np.array([h_max, s_max, v_max])

        # 5. Create Mask and Apply it
        # The mask will be white (255) where the colors are within the bounds, and black (0) elsewhere
        mask = cv2.inRange(hsv_image, lower_bound, upper_bound)
        
        # Bitwise-AND mask and original image to show only the selected colors
        result = cv2.bitwise_and(image, image, mask=mask)

        # 6. Display the images
        cv2.imshow("Original", image)
        cv2.imshow("Mask", mask)
        cv2.imshow("Result", result)

        # Wait for user input (1 ms delay)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == 27: # 'q' or ESC key
            break

    # Clean up and close all windows
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
