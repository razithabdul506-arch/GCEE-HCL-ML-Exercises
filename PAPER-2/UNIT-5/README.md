# Unit 5: Fine-Tuning Pre-trained Language Models

This unit focuses on fine-tuning a pre-trained language model for a Natural Language Processing (NLP) classification task. DistilBERT was fine-tuned using the Hugging Face Emotion dataset to classify text into six different emotion categories.

---

## Exercise 1: Emotion Classification Using Fine-Tuned DistilBERT

### Description

Implemented a multiclass emotion classification system by fine-tuning the pre-trained DistilBERT language model. The system identifies emotions expressed in text and classifies them into six categories: sadness, joy, love, anger, fear, and surprise.

### Dataset

**Dataset:** Hugging Face Emotion Dataset (`dair-ai/emotion`)

- Training samples: 16,000
- Validation samples: 2,000
- Testing samples: 2,000
- Total samples: 20,000
- Emotion categories: 6

### Methodology

1. Loaded the Emotion dataset from Hugging Face.
2. Explored the distribution of six emotion categories.
3. Loaded the pre-trained DistilBERT tokenizer.
4. Tokenized text samples with a maximum sequence length of 128.
5. Loaded DistilBERT with a sequence classification head.
6. Configured the model for six-class classification.
7. Fine-tuned the model for one epoch using the training dataset.
8. Evaluated performance using accuracy, precision, recall, and F1-score.
9. Generated a classification report and confusion matrix.
10. Tested the model using custom text inputs.
11. Saved the fine-tuned model and tokenizer for future predictions.

### Model Performance

**Model:** DistilBERT (`distilbert-base-uncased`)

| Metric | Validation | Testing |
|---|---:|---:|
| Accuracy | 92.80% | 91.70% |
| Precision | 92.82% | 91.62% |
| Recall | 92.80% | 91.70% |
| F1-score | 92.81% | 91.64% |

### Class-wise F1-score

| Emotion | F1-score |
|---|---:|
| Sadness | 95% |
| Joy | 94% |
| Love | 80% |
| Anger | 92% |
| Fear | 88% |
| Surprise | 72% |

### Custom Prediction Examples

The fine-tuned model was tested with new sentences.

- "I am extremely happy with my achievement." → Joy
- "I feel very sad and lonely today." → Sadness
- "I am afraid of losing someone I love." → Fear
- "This situation makes me very angry." → Anger
- "I love spending time with my family." → Love
- "Wow, I never expected this surprise!" → Surprise

### Workflow

Emotion Dataset → Data Exploration → DistilBERT Tokenization → Pre-trained Model Loading → Fine-Tuning → Model Evaluation → Confusion Matrix → Custom Text Prediction → Model Saving

---

## Technologies Used

- Python
- Google Colab
- PyTorch
- Hugging Face Transformers
- Hugging Face Datasets
- DistilBERT
- Scikit-learn
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## Learning Outcomes

- Understood pre-trained Transformer language models and transfer learning.
- Learned to fine-tune DistilBERT for a specific NLP classification task.
- Performed text preprocessing and tokenization using Hugging Face.
- Implemented multiclass emotion classification.
- Evaluated model performance using standard classification metrics.
- Visualized classification results using a confusion matrix.
- Applied the fine-tuned model to predict emotions in new text inputs.
- Saved and reused a fine-tuned Transformer model.