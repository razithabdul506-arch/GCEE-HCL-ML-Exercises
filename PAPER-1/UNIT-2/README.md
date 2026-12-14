# Paper 1 – Unit 2: Color and Camera Imaging Basics

This unit explores color-space conversion, halftoning techniques, focal length, field of view, pixel resolution, and depth of field through industrial image-processing experiments.

## Exercises

### 1. RGB to HSV and LAB Color Space Conversion
Converted industrial images into HSV and LAB color spaces, visualized individual channels, and performed red and blue component segmentation.

**Architecture:** Image Input → RGB to HSV / LAB Conversion → Channel Visualization → Color Thresholding → Segmentation → Comparison

### 2. Ordered and Error-Diffusion Halftoning
Implemented Bayer ordered dithering and Floyd–Steinberg error diffusion to convert grayscale industrial images into halftone patterns.

**Architecture:** Image Input → Grayscale Conversion → Ordered Dithering / Error Diffusion → Halftone Visualization → Comparison

### 3. Focal Length and Field of View Analysis
Simulated different focal lengths using image cropping and resizing, calculated horizontal and vertical FOV, and analyzed their relationship.

**Architecture:** Image Input → Focal Length Simulation → Image Cropping and Resizing → FOV Calculation → Graphical Comparison

### 4. Pixel Resolution Estimation and Depth of Field
Detected an industrial gear's outer boundary, estimated pixel resolution using an assumed physical dimension, and calculated theoretical Depth of Field using camera parameters.

**Architecture:** Image Input → Edge Detection → Contour Extraction → Diameter Estimation → Pixel Resolution Calculation → DOF Calculation

## Technologies and Libraries

| Technology / Library | Purpose |
|---|---|
| Python | Programming language |
| OpenCV (cv2) | Image processing and computer vision |
| NumPy | Numerical operations and calculations |
| Matplotlib | Image visualization and plotting |
| Google Colab | Notebook execution environment |

## Learning Outcomes

- Understand RGB, HSV, and LAB color representations.
- Perform color-based segmentation of industrial components.
- Implement ordered and error-diffusion halftoning.
- Analyze the relationship between focal length and field of view.
- Estimate pixel-to-physical resolution.
- Calculate theoretical camera Depth of Field.

## Exercise Status

| Exercise | Topic | Status |
|---|---|---|
| 01 | RGB to HSV and LAB Conversion | Completed |
| 02 | Ordered and Error-Diffusion Halftoning | Completed |
| 03 | Focal Length and FOV Analysis | Completed |
| 04 | Pixel Resolution and Depth of Field | Completed |

---

**Unit 2: Color and Camera Imaging Basics – Completed**