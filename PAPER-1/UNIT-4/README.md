# Unit 4 – Advanced Deep Learning for Vision Tasks

This unit focuses on advanced deep learning techniques for industrial computer vision, including similarity learning, unsupervised anomaly detection, memory-bank-based defect detection, and Vision Transformer architectures.

## Exercises

### Exercise 1: Siamese Network for Part Matching
- Developed a Siamese CNN with shared weights to compare industrial images and identify matching and non-matching pairs.
- Used contrastive loss to learn image similarity and evaluated the model using classification metrics and a confusion matrix.
- Achieved 79.5% test accuracy.

**Workflow:** Image Dataset → Image Preprocessing → Pair Generation → Shared CNN → Contrastive Loss → Similarity Prediction → Model Evaluation

### Exercise 2: Autoencoder for Anomaly Detection
- Developed a Convolutional Autoencoder trained exclusively on defect-free industrial surface images.
- Used reconstruction error and an anomaly threshold to identify defective images.
- Achieved 95% accuracy on the synthetic test dataset.

**Workflow:** Normal Images → Preprocessing → Autoencoder Training → Image Reconstruction → Reconstruction Error → Anomaly Detection → Visualization

### Exercise 3: PatchCore for Unsupervised Defect Detection
- Implemented a lightweight PatchCore-style anomaly detection system using pretrained ResNet18 features and a memory bank of normal image patches.
- Used nearest-neighbor distance to identify abnormal texture regions and generate anomaly maps.
- Achieved 98.57% accuracy on the synthetic test dataset.

**Workflow:** Normal Images → ResNet18 Feature Extraction → Memory Bank Construction → Test Image Feature Extraction → Nearest-Neighbor Distance → Anomaly Maps → Defect Detection

### Exercise 4: Vision Transformer (ViT) and CNN Comparison
- Implemented a CNN and a Vision Transformer for industrial surface image classification.
- Compared both architectures based on classification accuracy, training loss, inference time, and sample predictions.
- CNN achieved 100% accuracy, while ViT achieved 50% accuracy under the selected training configuration.

**Workflow:** Image Dataset → Preprocessing → CNN / ViT Architecture → Model Training → Classification → Performance Comparison

## Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | TensorFlow, Keras, PyTorch |
| Computer Vision | OpenCV |
| Models | Siamese CNN, Autoencoder, ResNet18, PatchCore-style Model, CNN, ViT |
| Libraries | NumPy, Matplotlib, Scikit-learn, Torchvision |
| Platform | Google Colab |
| Hardware Acceleration | NVIDIA GPU |

## Learning Outcomes

- Implemented Siamese Networks for image similarity learning and part matching.
- Applied Autoencoders for reconstruction-based anomaly detection.
- Explored memory-bank-based unsupervised defect detection using PatchCore-style methods.
- Implemented Vision Transformer architecture and compared it with CNNs.
- Gained practical experience in feature extraction, anomaly scoring, image reconstruction, and model evaluation.