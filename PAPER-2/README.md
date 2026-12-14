# Paper 2 – Machine Learning, Deep Learning and Generative AI

This repository contains the practical assignments completed as part of Paper 2, covering Machine Learning, Neural Networks, Transformer Architectures, Agentic AI, and Fine-Tuning Pre-trained Language Models.

The assignments focus on implementing machine learning and AI techniques to solve practical problems, developing intelligent applications, evaluating model performance, and understanding modern AI workflows.

---

## Unit 1 – Data Analytics and Machine Learning

### Exercise 1: Supply Chain Intelligence Dashboard Using Power BI

**Description:**

Developed an interactive Supply Chain Intelligence Dashboard using Power BI to analyze business performance across revenue, product sales, logistics, inventory, and quality control.

**Dashboard Components:**
- Key Performance Indicators (KPIs): Total Revenue, Products Sold, Average Shipping Time, and Inspection Pass Rate.
- Revenue analysis across skincare, haircare, and cosmetics.
- Geographic revenue hotspots using map visualization.
- Quality performance using a gauge chart.
- Logistics analysis comparing transportation modes.
- Inventory and production balance.
- Quality control inspection status.

**Key Insights:**
- Total Revenue: 577.60K.
- Total Products Sold: 46K.
- Average Shipping Time: 5.75 hours.
- Inspection Pass Rate: 39%.
- Skincare contributed 41.8% of total revenue.
- Sea transportation recorded the longest average shipping time at 7.12 hours.

**Workflow:**

Dataset → Data Preparation → Data Analysis → KPI Development → Visualization → Interactive Power BI Dashboard

### Exercise 2: Cyclone Intensity Classification Using Machine Learning

**Description:**

Developed a cyclone image classification system using image processing and machine learning techniques to predict relative cyclone intensity from satellite images.

**Dataset:**
- Total images: 10,538.
- Unique cyclone IDs: 485.
- Three intensity categories: Weak, Moderate, and Strong.
- Intensity labels generated using wind-speed quantiles.

**Methodology:**
1. Loaded cyclone images and corresponding metadata.
2. Performed image preprocessing and visualization.
3. Generated intensity labels using wind-speed quantiles.
4. Extracted image features using Histogram of Oriented Gradients (HOG).
5. Applied cyclone-ID-based grouped train-test splitting.
6. Trained K-Nearest Neighbors, Support Vector Machine, and Random Forest classifiers.
7. Compared models using classification performance metrics.
8. Evaluated predictions using accuracy and other classification metrics.

**Best-Performing Model:** Support Vector Machine (SVM)

**Test Accuracy:** 64.95%

**Workflow:**

Cyclone Images → Image Preprocessing → HOG Feature Extraction → Grouped Train-Test Split → Model Training → Model Comparison → Performance Evaluation → Intensity Prediction

---

## Unit 2 – Neural Networks and Deep Learning

### Exercise 1: Multiclass Sentiment Analysis Using Neural Networks

**Description:**

Implemented a multiclass sentiment classification system using neural network architectures. The objective was to classify text into three sentiment categories: Negative, Neutral, and Positive.

**Dataset:**

Hugging Face Multiclass Sentiment Analysis Dataset (`Sp1786/multiclass-sentiment-analysis-dataset`).

**Implemented Models:**
1. Feedforward Neural Network (NN).
2. Simple Recurrent Neural Network (RNN).
3. Bidirectional Long Short-Term Memory (BiLSTM).
4. Bidirectional Gated Recurrent Unit (BiGRU).

**Methodology:**
- Loaded and explored the sentiment dataset.
- Performed text preprocessing and tokenization.
- Converted text into numerical representations.
- Implemented multiple neural network architectures using TensorFlow and Keras.
- Trained and evaluated the models.
- Compared their performance using accuracy and classification metrics.

**Known Results:**
- Baseline Feedforward Neural Network: approximately 67% accuracy.
- Optimized Neural Network using KerasTuner: approximately 67.3% accuracy.
- Simple RNN: approximately 0.37 accuracy.

The different architectures were implemented and compared to understand their ability to learn sentiment patterns from textual data.

**Workflow:**

Sentiment Dataset → Text Preprocessing → Tokenization → Neural Network Model Development → Model Training → Performance Evaluation → Architecture Comparison

---

## Unit 3 – Transformer Models and Text Generation

### Exercise 1: Transformer-Based Headline Generation Using MediaSum

**Description:**

Developed a custom Encoder-Decoder Transformer model for abstractive headline generation using the MediaSum dataset. The Transformer architecture was implemented from scratch rather than relying on a pre-trained Transformer model.

**Dataset:** MediaSum (`nbroad/mediasum`)

**Dataset Details:**
- Total samples: 24,000.
- Training samples: 20,000.
- Validation samples: 2,000.
- Testing samples: 2,000.

**Implementation Details:**
- Developed a custom SentencePiece BPE tokenizer.
- Vocabulary size: 16,000.
- Special tokens: PAD, UNK, BOS, and EOS.
- Maximum input sequence length: 2,048.
- Maximum output sequence length: 128.
- Implemented a custom Encoder-Decoder Transformer architecture.
- Model parameters: approximately 37.09 million.
- Batch size: 4.
- Training environment: Google Colab with NVIDIA Tesla T4 GPU.

**Methodology:**
1. Loaded and prepared the MediaSum dataset.
2. Created a custom SentencePiece tokenizer.
3. Tokenized input transcripts and target headlines.
4. Implemented Transformer encoder and decoder components.
5. Configured positional encoding, attention mechanisms, and feed-forward layers.
6. Trained the Transformer model.
7. Generated headlines from input text.
8. Evaluated generated summaries using ROUGE metrics.

**Workflow:**

MediaSum Dataset → Data Preparation → Custom Tokenizer → Input and Target Tokenization → Encoder-Decoder Transformer → Model Training → Headline Generation → ROUGE Evaluation

---

## Unit 4 – Agentic AI and Multi-Agent Systems

### Exercise 1: Multi-Agent Job Application System Using LangGraph

**Description:**

Developed an AI-powered multi-agent job application system using LangGraph. The application automates important stages of the job application process by coordinating specialized AI agents.

**Agent Components:**

1. **Resume Analyzer Agent**
   - Analyzes the candidate's resume.
   - Extracts relevant skills, qualifications, and experience.

2. **Job Matcher Agent**
   - Compares candidate qualifications with job requirements.
   - Evaluates job suitability.

3. **Application Writer Agent**
   - Generates customized job application content.
   - Prepares application responses based on candidate information and job requirements.

**Methodology:**
- Accepted resume and job-related information as input.
- Used specialized agents for resume analysis, job matching, and application generation.
- Integrated agents through a LangGraph workflow.
- Implemented conditional routing based on job suitability.
- Used Gemini API for AI-powered processing.
- Generated customized job application content.

**Workflow:**

Resume Input + Job Description → Resume Analyzer Agent → Job Matcher Agent → Conditional Routing → Application Writer Agent → Generated Job Application

**Technologies:**
- Python
- LangGraph
- Gemini API
- Large Language Models (LLMs)
- Multi-Agent Architecture

---

## Unit 5 – Fine-Tuning Pre-trained Language Models

### Exercise 1: Emotion Classification Using Fine-Tuned DistilBERT

**Description:**

Fine-tuned a pre-trained DistilBERT language model for multiclass emotion classification using the Hugging Face Emotion dataset.

The model identifies six emotion categories: Sadness, Joy, Love, Anger, Fear, and Surprise.

**Dataset:** Hugging Face Emotion Dataset (`dair-ai/emotion`)

**Dataset Details:**
- Training samples: 16,000.
- Validation samples: 2,000.
- Testing samples: 2,000.
- Total samples: 20,000.
- Emotion categories: 6.

**Methodology:**
1. Loaded and explored the Emotion dataset.
2. Analyzed the distribution of emotion categories.
3. Loaded the pre-trained DistilBERT tokenizer.
4. Tokenized text samples with a maximum sequence length of 128.
5. Loaded DistilBERT with a sequence classification head.
6. Fine-tuned the model for one epoch.
7. Evaluated performance using accuracy, precision, recall, and F1-score.
8. Generated a classification report and confusion matrix.
9. Tested the model using custom text inputs.
10. Saved the fine-tuned model and tokenizer.

**Model:** DistilBERT (`distilbert-base-uncased`)

**Model Performance:**

| Evaluation Metric | Validation | Testing |
|---|---:|---:|
| Accuracy | 92.80% | 91.70% |
| Precision | 92.82% | 91.62% |
| Recall | 92.80% | 91.70% |
| F1-score | 92.81% | 91.64% |

**Class-wise F1-score:**

| Emotion | F1-score |
|---|---:|
| Sadness | 95% |
| Joy | 94% |
| Love | 80% |
| Anger | 92% |
| Fear | 88% |
| Surprise | 72% |

**Workflow:**

Emotion Dataset → Text Preprocessing → DistilBERT Tokenization → Pre-trained Model Loading → Fine-Tuning → Model Evaluation → Confusion Matrix → Custom Text Prediction → Model Saving

---

## Technologies and Tools Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analytics | Power BI, Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Deep Learning | TensorFlow, Keras, PyTorch |
| Computer Vision / Image Processing | OpenCV, Scikit-image |
| Natural Language Processing | Hugging Face Transformers, Hugging Face Datasets |
| Transformer Models | Custom Encoder-Decoder Transformer, DistilBERT |
| Tokenization | SentencePiece, DistilBERT Tokenizer |
| Generative AI | Gemini API |
| Agentic AI | LangGraph, Multi-Agent Systems |
| Data Visualization | Matplotlib, Seaborn |
| Development Environment | Google Colab, Jupyter Notebook, Python IDEs |

---

## Overall Learning Outcomes

Through these five units, the following concepts and practical skills were developed:

- Created interactive business intelligence dashboards using Power BI.
- Applied image processing and machine learning techniques for cyclone intensity classification.
- Implemented and compared multiple neural network architectures for sentiment analysis.
- Understood recurrent neural networks and their variants, including LSTM and GRU.
- Designed and trained a custom Encoder-Decoder Transformer from scratch.
- Applied abstractive headline generation using the MediaSum dataset.
- Developed a multi-agent AI application using LangGraph and Gemini API.
- Understood agent coordination and conditional workflow routing.
- Fine-tuned a pre-trained DistilBERT model for multiclass text classification.
- Evaluated machine learning and deep learning models using appropriate performance metrics.
- Applied AI and machine learning techniques to practical problem-solving scenarios.

---

## Repository Structure

The assignments are organized unit-wise for easy navigation and execution.

```text
Paper-2/
│
├── Unit-1/
│   ├── PowerBI_Supply_Chain_Dashboard/
│   ├── Cyclone_Image_Classification/
│   └── README.md
│
├── Unit-2/
│   ├── Multiclass_Sentiment_Analysis/
│   └── README.md
│
├── Unit-3/
│   ├── Transformer_MediaSum_Headline_Generation/
│   └── README.md
│
├── Unit-4/
│   ├── MultiAgent_Job_Application_System/
│   └── README.md
│
├── Unit-5/
│   ├── DistilBERT_Emotion_Classification/
│   └── README.md
│
└── README.md
```

---

## Conclusion

Paper 2 provided practical experience in different areas of Artificial Intelligence, Machine Learning, Deep Learning, and Generative AI. The assignments progressed from data analytics and traditional machine learning to neural network architectures, custom Transformer development, multi-agent systems, and fine-tuning pre-trained language models.

Each unit involved implementing practical solutions, understanding model architectures, processing datasets, training models, evaluating performance, and analyzing results. These exercises strengthened the understanding of modern AI technologies and their applications in real-world problem-solving.