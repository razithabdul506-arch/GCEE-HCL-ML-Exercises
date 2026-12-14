# Unit 5 – Vision-Based Non-Destructive Testing

This unit focuses on applying classical computer vision and image-processing techniques for non-destructive industrial inspection, including crack detection, PCB inspection, surface defect classification, and thermal anomaly detection.

## Exercises

### Exercise 1: Crack Detection Using Classical Image Processing
- Generated a synthetic metallic surface containing cracks.
- Applied Gaussian filtering, Canny edge detection, morphological closing, and contour detection.
- Detected and highlighted crack regions.
- Calculated crack area percentage.

**Workflow:** Image Generation → Gaussian Blur → Canny Edge Detection → Morphological Closing → Contour Detection → Crack Highlighting

### Exercise 2: PCB Inspection Using Template Matching
- Generated reference and defective PCB images.
- Applied template matching and image-region comparison.
- Identified and highlighted a missing PCB component.

**Workflow:** Reference PCB → Test PCB → Template Matching → Region Comparison → Missing Component Detection

### Exercise 3: Rule-Based Surface Defect Segmentation and Classification
- Generated industrial surface images containing spots, scratches, and patches.
- Applied binary thresholding and contour extraction.
- Classified defects using area, aspect ratio, and circularity.

**Workflow:** Image Generation → Gaussian Blur → Thresholding → Contour Extraction → Geometric Feature Analysis → Defect Classification

### Exercise 4: Infrared Thermal Map Analysis
- Generated a synthetic infrared thermal map containing abnormal heating zones.
- Applied temperature thresholding and contour detection.
- Identified and highlighted thermal hotspots.
- Calculated temperature statistics and hotspot area percentage.

**Workflow:** Thermal Image Generation → Temperature Thresholding → Hotspot Segmentation → Contour Detection → Thermal Analysis

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Numerical Processing | NumPy |
| Visualization | Matplotlib |
| Platform | Google Colab |

## Learning Outcomes

- Applied classical image-processing techniques for crack detection.
- Implemented PCB inspection using template matching.
- Performed rule-based surface defect segmentation and classification.
- Analyzed infrared thermal maps to identify abnormal heating zones.
- Gained practical experience in non-destructive industrial inspection.