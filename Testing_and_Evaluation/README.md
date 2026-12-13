\# Testing and Evaluation



This folder contains the testing and evaluation details of my CyberSakhi Chat project.



During the development of this project, I worked on machine-learning models to identify cyberbullying, SMS spam and email spam. I evaluated these models using prepared datasets and tested the main features of the web application.



\## 1. Models Evaluated



The following machine-learning models were evaluated:



| Model | Test Records | Accuracy |

|---|---:|---:|

| Cyberbullying Detection | 3,410 | 91.55% |

| Combined SMS Spam Detection | 1,142 | 98.16% |

| Email Spam Detection | 574 | 98.78% |



These results were obtained using the evaluation scripts available in the project's `scripts` folder.



\## 2. Evaluation Metrics



The models were evaluated using the following measures:



\- Accuracy

\- Precision

\- Recall

\- F1-score

\- Support

\- Confusion Matrix



\## 3. Application Testing



The main application features tested during development include:



\- User registration and login

\- Private messaging

\- Group messaging

\- Normal message handling

\- High-risk message detection

\- Need Help section



The application uses different risk-warning categories to help users review potentially harmful messages.



\## 4. Folder Contents



| File / Folder | Purpose |

|---|---|

| model\_metrics.md | Detailed model performance |

| testing\_methodology.md | Testing process and approach |

| confusion\_matrices/ | Confusion matrix results |

| evaluation\_results.csv | Summary of model evaluation results |



\## 5. Additional Information



The phishing detection model was explored separately but is not integrated into the current chat application.



The reported evaluation results describe performance on specific test datasets. They do not guarantee identical performance on every real-world conversation.



CyberSakhi Chat is a prototype developed to support safer digital communication.

