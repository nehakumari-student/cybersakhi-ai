\# Testing Methodology



\## 1. Introduction



Testing was carried out to check the performance of the machine learning models used in the CyberSakhi Chat project. The main aim was to understand how accurately the models classify messages and identify their limitations.



\## 2. Model Evaluation



Three models were evaluated separately using their respective test datasets:



| Model | Evaluation Script | Test Records |

|---|---|---:|

| Cyberbullying Detection | `evaluate\_cyberbullying.py` | 3,410 |

| Combined SMS Spam Detection | `evaluate\_combined\_sms.py` | 1,142 |

| Email Spam Detection | `evaluate\_email\_spam.py` | 574 |



Each evaluation script loads the relevant trained model and test data, generates predictions, and calculates performance metrics.



\## 3. Evaluation Metrics



The following metrics were used:



\- \*\*Accuracy:\*\* The percentage of all predictions that were correct.

\- \*\*Precision:\*\* How many messages predicted as a particular class actually belonged to that class.

\- \*\*Recall:\*\* How many messages belonging to a class were correctly identified.

\- \*\*F1-score:\*\* A combined measure of precision and recall.

\- \*\*Confusion Matrix:\*\* A table showing correct and incorrect predictions for each class.



\## 4. Application Testing



During development, the following application features were checked:



\- User registration and login.

\- Private messaging between users.

\- Group messaging.

\- Handling of normal messages.

\- Detection and warning for selected high-risk messages.

\- Availability of the Need Help section.



The application was also checked to ensure that normal messages could be sent without unnecessary risk warnings.



\## 5. Testing Limitations



\- Model performance depends on the quality and coverage of the datasets.

\- Some harmful or suspicious messages may not be identified correctly.

\- Some harmless messages may receive incorrect warnings.

\- Language variations, context, spelling mistakes, and mixed-language messages can affect predictions.

\- The evaluation results do not guarantee perfect detection in real-world conversations.



\## 6. Conclusion



The evaluation helped measure the performance of the three machine learning models and identify areas for improvement. Testing is an important part of developing CyberSakhi Chat, and further testing with more diverse messages and users will help improve its reliability.

