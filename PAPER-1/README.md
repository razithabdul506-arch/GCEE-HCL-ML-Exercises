# Paper 1 – Computer Vision and Industrial Vision

This repository contains practical exercises covering computer vision fundamentals, image processing, deep learning for vision tasks, advanced anomaly detection, and vision-based non-destructive testing for industrial inspection applications.

## Unit 1 – Computer Vision Fundamentals

### Exercise 1: Sobel and Canny Edge Detection
- Implemented Sobel and Canny edge detection to identify boundaries and edges in images.
- Applied grayscale conversion and Gaussian filtering before edge detection.

**Workflow:** Image Input → Grayscale Conversion → Gaussian Blur → Sobel / Canny → Edge Visualization

### Exercise 2: Morphological Opening and Closing
- Implemented morphological opening and closing to remove noise and fill small gaps in binary images.
- Compared different kernel sizes and their effects on image processing.

**Workflow:** Image Input → Grayscale Conversion → Otsu Thresholding → Binary Mask → Opening / Closing → Cleaned Mask

### Exercise 3: Defect Segmentation Using Otsu and Adaptive Thresholding
- Compared Otsu, Adaptive Mean, and Adaptive Gaussian thresholding for industrial defect segmentation.
- Applied noise reduction and morphological operations to improve segmentation.

**Workflow:** Image Input → Grayscale Conversion → Otsu / Adaptive Thresholding → Noise Reduction → Morphological Processing → Segmentation Comparison

### Exercise 4: SIFT and ORB Feature Matching
- Implemented SIFT and ORB feature detection and descriptor matching.
- Applied Lowe's ratio test and RANSAC homography for image alignment.

**Workflow:** Image Input → SIFT / ORB Detection → Descriptor Matching → Lowe's Ratio Test → RANSAC Homography → Image Alignment

---

## Unit 2 – Color and Camera Imaging Basics

### Exercise 1: RGB to HSV and LAB Conversion
- Converted images into HSV and LAB color spaces.
- Visualized individual channels and performed color-based segmentation using thresholding.

**Workflow:** Image Input → HSV / LAB Conversion → Channel Visualization → Color Thresholding → Segmentation → Comparison

### Exercise 2: Ordered and Error-Diffusion Halftoning
- Implemented ordered dithering using a Bayer matrix.
- Applied Floyd–Steinberg error diffusion and compared both halftoning techniques.

**Workflow:** Image Input → Grayscale Conversion → Ordered Dithering / Error Diffusion → Halftone Visualization → Comparison

### Exercise 3: Focal Length and Field of View Analysis
- Simulated different focal lengths using image cropping and resizing.
- Calculated horizontal and vertical Field of View (FOV) for different focal lengths.

**Workflow:** Image Input → Focal Length Simulation → Image Cropping and Resizing → FOV Calculation → Graphical Comparison

### Exercise 4: Pixel Resolution and Depth of Field
- Estimated object dimensions using image-based contour detection.
- Calculated pixel resolution, hyperfocal distance, and depth of field using assumed camera parameters.

**Workflow:** Image Input → Edge Detection → Contour Extraction → Diameter Estimation → Pixel Resolution Calculation → DOF Calculation

---

## Unit 3 – Deep Learning for Vision Tasks

### Exercise 1: Industrial Defect Classification Using MobileNetV2
- Fine-tuned MobileNetV2 using transfer learning for industrial surface defect classification.
- Classified six types of defects using the NEU-DET dataset.
- Evaluated performance using accuracy, precision, recall, F1-score, and confusion matrix.

**Workflow:** NEU-DET Dataset → Image Preprocessing → MobileNetV2 → Transfer Learning → Defect Classification → Model Evaluation

### Exercise 2: Industrial Defect Detection Using YOLOv5
- Prepared and converted NEU-DET annotations into YOLO format.
- Trained YOLOv5 Nano for industrial defect detection.
- Evaluated detection performance using precision, recall, mAP, and bounding-box predictions.

**Workflow:** NEU-DET Dataset → XML Annotation Conversion → YOLO Dataset Preparation → YOLOv5 Training → Defect Detection → Evaluation

### Exercise 3: Crack Segmentation Using U-Net
- Implemented a lightweight U-Net architecture for pixel-level crack segmentation.
- Trained the model using crack images and corresponding segmentation masks.
- Visualized predicted masks and compared them with ground-truth masks.

**Workflow:** Crack Dataset → Image and Mask Preprocessing → U-Net Training → Pixel-Level Segmentation → Prediction Visualization → Model Evaluation

### Exercise 4: Industrial Image Enhancement Using ESRGAN
- Implemented ESRGAN-based image enhancement using a pretrained model.
- Enhanced low-resolution industrial surface images with 4× upscaling.
- Compared original and enhanced image dimensions and visual quality.

**Workflow:** Low-Resolution Image → Pretrained ESRGAN → Feature Enhancement → 4× Super-Resolution → Enhanced Image Comparison

---

## Unit 4 – Advanced Deep Learning for Vision Tasks

### Exercise 1: Siamese Network for Part Matching
- Developed a Siamese CNN with shared weights to compare industrial images and identify matching and non-matching pairs.
- Used contrastive loss and evaluated the model using classification metrics and a confusion matrix.
- Achieved 79.5% test accuracy.

**Workflow:** Image Dataset → Image Preprocessing → Pair Generation → Shared CNN → Contrastive Loss → Similarity Prediction → Model Evaluation

### Exercise 2: Autoencoder for Anomaly Detection
- Developed a Convolutional Autoencoder trained using defect-free industrial surface images.
- Used reconstruction error and an anomaly threshold to identify defective images.
- Achieved 95% accuracy on the synthetic test dataset.

**Workflow:** Normal Images → Preprocessing → Autoencoder Training → Image Reconstruction → Reconstruction Error → Anomaly Detection → Visualization

### Exercise 3: PatchCore-Style Unsupervised Defect Detection
- Implemented a lightweight PatchCore-style system using pretrained ResNet18 features and a memory bank of normal image patches.
- Used nearest-neighbor distance to identify abnormal texture regions and generate anomaly maps.
- Achieved 98.57% accuracy on the synthetic test dataset.

**Workflow:** Normal Images → ResNet18 Feature Extraction → Memory Bank Construction → Test Image Feature Extraction → Nearest-Neighbor Distance → Anomaly Maps → Defect Detection

### Exercise 4: Vision Transformer and CNN Comparison
- Implemented a CNN and a Vision Transformer for industrial surface image classification.
- Compared classification accuracy, training loss, inference time, and sample predictions.
- CNN achieved 100% accuracy, while ViT achieved 50% accuracy under the selected training configuration.

**Workflow:** Image Dataset → Preprocessing → CNN / ViT Architecture → Model Training → Classification → Performance Comparison

---

## Unit 5 – Vision-Based Non-Destructive Testing

### Exercise 1: Crack Detection Using Classical Image Processing
- Generated a synthetic metallic surface containing cracks.
- Applied Gaussian filtering, Canny edge detection, morphological closing, and contour detection.
- Detected and highlighted crack regions and calculated crack area percentage.

**Workflow:** Image Generation → Gaussian Blur → Canny Edge Detection → Morphological Closing → Contour Detection → Crack Highlighting

### Exercise 2: PCB Inspection Using Template Matching
- Generated reference and defective PCB images.
- Applied template matching and image-region comparison.
- Identified and highlighted missing PCB components.

**Workflow:** Reference PCB → Test PCB → Template Matching → Region Comparison → Missing Component Detection

### Exercise 3: Rule-Based Surface Defect Segmentation and Classification
- Generated industrial surface images containing spots, scratches, and patches.
- Applied binary thresholding and contour extraction.
- Classified defects using area, aspect ratio, and circularity.

**Workflow:** Image Generation → Gaussian Blur → Thresholding → Contour Extraction → Geometric Feature Analysis → Defect Classification

### Exercise 4: Infrared Thermal Map Analysis
- Generated a synthetic infrared thermal map containing abnormal heating zones.
- Applied temperature thresholding and contour detection.
- Identified and highlighted thermal hotspots and calculated temperature statistics.

**Workflow:** Thermal Image Generation → Temperature Thresholding → Hotspot Segmentation → Contour Detection → Thermal Analysis

---

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Deep Learning Frameworks | TensorFlow, Keras, PyTorch |
| Image Processing | NumPy |
| Visualization | Matplotlib |
| Machine Learning | Scikit-learn |
| Object Detection | YOLOv5 |
| Deep Learning Architectures | MobileNetV2, U-Net, ESRGAN, Siamese CNN, Autoencoder, ResNet18, Vision Transformer |
| Feature Detection | SIFT, ORB |
| Platform | Google Colab, VS Code |
| Hardware Acceleration | NVIDIA GPU |

## Overall Learning Outcomes

- Gained practical experience in image processing, filtering, thresholding, morphological operations, and edge detection.
- Implemented feature detection, descriptor matching, image alignment, and camera-related calculations.
- Applied deep learning architectures for industrial image classification, object detection, segmentation, and super-resolution.
- Explored similarity learning and unsupervised anomaly detection using Siamese Networks, Autoencoders, and PatchCore-style methods.
- Compared CNN and Vision Transformer architectures for image classification.
- Implemented non-destructive inspection techniques for crack detection, PCB inspection, surface defect classification, and thermal anomaly detection.
- Gained experience in dataset preparation, model training, evaluation, visualization, and model saving.

## Conclusion

Paper 1 provided practical exposure to computer vision and industrial vision applications through five units of implementation-based exercises. The exercises covered fundamental image-processing techniques, camera imaging concepts, deep learning architectures, unsupervised anomaly detection, and non-destructive industrial inspection.

The implementations strengthened practical understanding of how computer vision techniques can be applied to automated quality inspection, defect identification, image enhancement, and industrial monitoring.