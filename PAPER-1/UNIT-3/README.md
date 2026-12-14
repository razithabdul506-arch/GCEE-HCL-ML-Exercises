# Unit 3 – Deep Learning for Vision Tasks

This unit focuses on applying deep learning techniques to industrial computer vision tasks, including defect classification, object detection, crack segmentation, and image enhancement.

## Exercises

### Exercise 1: Industrial Defect Classification using MobileNetV2
- Fine-tuned a pretrained MobileNetV2 model using the NEU-DET dataset to classify six types of industrial surface defects.
- Implemented transfer learning, model training, validation, and performance evaluation using a confusion matrix and classification metrics.

**Workflow:** Image Dataset → Preprocessing → MobileNetV2 → Transfer Learning → Classification → Model Evaluation

### Exercise 2: Industrial Defect Detection using YOLOv5
- Implemented YOLOv5 for detecting and localizing industrial surface defects using bounding boxes.
- Converted XML annotations into YOLO format, trained the YOLOv5 Nano model, and evaluated detection performance using precision, recall, and mAP.

**Workflow:** Image Dataset → XML Annotation Conversion → YOLO Format → YOLOv5 Training → Defect Detection → Performance Evaluation

### Exercise 3: Crack Segmentation using U-Net
- Developed a lightweight U-Net model to identify and segment cracks in surface images.
- Trained the model using image-mask pairs and evaluated its performance through training metrics and predicted segmentation masks.

**Workflow:** Image Dataset → Mask Preparation → Preprocessing → U-Net Model → Model Training → Crack Segmentation → Visualization

### Exercise 4: Industrial Image Enhancement using ESRGAN
- Implemented a pretrained ESRGAN model to enhance the resolution of industrial surface images.
- Applied 4× super-resolution and compared the original and enhanced images to observe improvements in image resolution and surface detail visualization.

**Workflow:** Low-Resolution Image → Pretrained ESRGAN → 4× Super-Resolution → Enhanced Image → Comparison → Saving Output

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow, Keras, PyTorch |
| Computer Vision | OpenCV |
| Models | MobileNetV2, YOLOv5, U-Net, ESRGAN |
| Libraries | NumPy, Matplotlib, Scikit-learn, Spandrel |
| Platform | Google Colab |
| Hardware Acceleration | NVIDIA Tesla T4 GPU |

## Learning Outcomes

- Applied transfer learning for industrial defect classification.
- Implemented object detection using YOLOv5.
- Developed a U-Net architecture for crack segmentation.
- Applied ESRGAN for deep learning-based image super-resolution.
- Gained practical experience in training, evaluating, and applying deep learning models to industrial vision problems.