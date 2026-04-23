# Color Detection Project 🎨

A beginner-friendly Python application that uses OpenCV to interactively identify and isolate colors in images. This tool allows you to pick specific colors from an image using mouse clicks and fine-tune your color masks in real-time using UI trackbars across the HSV color space.

## Features
- **Interactive Color Picking:** Left-click anywhere on the image to view the exact RGB, BGR, and HSV values of the selected pixel in your console.
- **Dynamic Masking:** Real-time trackbars to adjust Hue, Saturation, and Value (HSV) thresholds.
- **Side-by-Side Visualization:** View the original image, the applied black-and-white mask, and the masked output simultaneously.
- **Color Space Demonstration:** Provides a clear understanding of the difference between RGB (Red, Green, Blue) and HSV (Hue, Saturation, Value) color spaces and why HSV is preferred for object/color detection.

## Setup Instructions

### 1. Prerequisites
Ensure you have Python installed (Python 3.6 or later is recommended). You can download it from [python.org](https://www.python.org/).

### 2. Install Dependencies
This project requires OpenCV and NumPy. Install them via your terminal or command prompt:

```bash
pip install opencv-python numpy
```

## Usage Instructions

1. **Run the Script:**
   Open your terminal/command prompt, navigate to the project directory, and run the script by providing the path to an image using the `--image` flag.

   ```bash
   python color_detect.py --image path/to/your/image.jpg
   ```
   *Example:*
   ```bash
   python color_detect.py --image sample.jpg
   ```

2. **Interact with the Windows:**
   - **Original Window:** Left-click on any part of the image to output the pixel's exact RGB/HSV values to the console.
   - **Controls Window:** Move the `H Min/Max`, `S Min/Max`, and `V Min/Max` sliders to adjust the lower and upper bounds of your mask.
   - **Mask & Result Windows:** Watch your mask and final filtered image update in real time as you adjust the trackbars.

3. **Quit the Application:**
   Press the `q` or `ESC` key while focusing on any of the image windows to safely exit the application.

## Screenshots

> *Add your screenshots demonstrating detection below:*

1. **Original Image:**
   <!-- Add screenshot 1 here -->
   
2. **Adjusting Trackbars & Masking:**
   <!-- Add screenshot 2 here -->
   
3. **Console Output & Final Result:**
   <!-- Add screenshot 3 here -->
