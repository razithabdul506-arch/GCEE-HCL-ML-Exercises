# Paper 1 – Unit 1: Computer Vision Fundamentals

This unit covers fundamental computer vision techniques for industrial image processing, edge detection, defect segmentation, and feature extraction.

## Exercises

### 1. Sobel and Canny Edge Detection
Implemented Sobel and Canny algorithms to detect edges and identify structural boundaries in industrial component images.

**Architecture:** Image Input → Grayscale Conversion → Gaussian Blur → Sobel / Canny → Edge Visualization

### 2. Morphological Opening and Closing
Applied morphological operations to binary industrial images to remove small foreground noise and fill holes or gaps.

**Architecture:** Image Input → Grayscale Conversion → Otsu Thresholding → Binary Mask → Opening / Closing → Cleaned Mask

### 3. Defect Segmentation Using Otsu and Adaptive Thresholding
Compared global and adaptive thresholding techniques to identify potential surface defects in industrial images.

**Architecture:** Image Input → Grayscale Conversion → Otsu / Adaptive Thresholding → Noise Reduction → Morphological Opening → Segmentation Comparison

### 4. SIFT/ORB Feature Extraction
Implemented SIFT and ORB algorithms to detect and match distinctive features in industrial components, followed by geometric verification and image alignment.

**Architecture:** Image Input → Rotation → SIFT / ORB Detection → Descriptor Matching → Lowe's Ratio Test → RANSAC Homography → Image Alignment

## Technologies and Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Programming language |
| OpenCV (cv2) | Image processing and feature extraction |
| NumPy | Numerical operations |
| Matplotlib | Image visualization and comparison |
| Google Colab | Notebook execution environment |

## Learning Outcomes

- Understand fundamental image processing techniques.
- Perform edge detection and morphological operations.
- Apply global and adaptive thresholding for defect segmentation.
- Extract and match image features using SIFT and ORB.
- Perform geometric verification and image alignment.

## Exercise Status

| Exercise | Topic | Status |
|---|---|---|
| 01 | Sobel and Canny Edge Detection | Completed |
| 02 | Morphological Opening and Closing | Completed |
| 03 | Otsu and Adaptive Thresholding | Completed |
| 04 | SIFT/ORB Feature Extraction | Completed |

**Unit 1 – Computer Vision Fundamentals: Completed**