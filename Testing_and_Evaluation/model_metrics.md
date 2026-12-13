\# Model Evaluation Metrics



This document presents the evaluation results of the three machine-learning models used in the development of CyberSakhi Chat.



The models were evaluated using separate test datasets through Python evaluation scripts.



\## 1. Cyberbullying Detection Model



\*\*Evaluation script:\*\* `evaluate\_cyberbullying.py`



\- Test records: 3,410

\- Accuracy: 91.55%



\### Classification Report



| Class | Precision | Recall | F1-score | Support |

|---|---:|---:|---:|---:|

| Bullying | 0.93 | 0.93 | 0.93 | 2,114 |

| Non-bullying | 0.89 | 0.89 | 0.89 | 1,296 |

| Macro Average | 0.91 | 0.91 | 0.91 | 3,410 |

| Weighted Average | 0.92 | 0.92 | 0.92 | 3,410 |



\### Confusion Matrix



| Actual / Predicted | Bullying | Non-bullying |

|---|---:|---:|

| Bullying | 1,964 | 150 |

| Non-bullying | 138 | 1,158 |



\## 2. Combined SMS Spam Detection Model



\*\*Evaluation script:\*\* `evaluate\_combined\_sms.py`



\- Test records: 1,142

\- Accuracy: 98.16%



\### Classification Report



| Class | Precision | Recall | F1-score | Support |

|---|---:|---:|---:|---:|

| Ham | 1.00 | 0.98 | 0.99 | 969 |

| Spam | 0.90 | 0.98 | 0.94 | 173 |

| Macro Average | 0.95 | 0.98 | 0.97 | 1,142 |

| Weighted Average | 0.98 | 0.98 | 0.98 | 1,142 |



\### Confusion Matrix



| Actual / Predicted | Ham | Spam |

|---|---:|---:|

| Ham | 951 | 18 |

| Spam | 3 | 170 |



\## 3. Email Spam Detection Model



\*\*Evaluation script:\*\* `evaluate\_email\_spam.py`



\- Test records: 574

\- Accuracy: 98.78%



\### Classification Report



| Class | Precision | Recall | F1-score | Support |

|---|---:|---:|---:|---:|

| Legitimate | 0.99 | 1.00 | 0.99 | 489 |

| Spam | 0.99 | 0.93 | 0.96 | 85 |

| Macro Average | 0.99 | 0.96 | 0.98 | 574 |

| Weighted Average | 0.99 | 0.99 | 0.99 | 574 |



\### Confusion Matrix



| Actual / Predicted | Legitimate | Spam |

|---|---:|---:|

| Legitimate | 488 | 1 |

| Spam | 6 | 79 |



\## 4. Understanding the Evaluation Metrics



\### Accuracy

The percentage of total predictions that the model classified correctly.



\### Precision

The proportion of positive predictions that were actually correct.



\### Recall

The proportion of actual positive samples that the model successfully identified.



\### F1-score

A combined measure of precision and recall.



\### Support

The number of actual samples available in each class in the test dataset.



\### Confusion Matrix

A table that shows correct and incorrect predictions made by a model.



\## 5. TF-IDF



TF-IDF stands for Term Frequency-Inverse Document Frequency.



It is a text-processing technique that converts words into numerical features so that machine-learning algorithms can process text data.



\## 6. Evaluation Observations



\- The email spam model achieved the highest reported accuracy among these three models.

\- The combined SMS spam model achieved 98.16% accuracy.

\- The cyberbullying model achieved 91.55% accuracy.

\- The confusion matrices show that all three models made some incorrect predictions.



\## 7. Limitations



These results represent performance on the respective test datasets. Real-world performance may differ because of language variations, spelling, context and unfamiliar message patterns.



A high accuracy score alone does not guarantee that every harmful message will be detected correctly.

