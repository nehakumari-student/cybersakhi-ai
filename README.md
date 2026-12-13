
# CyberSakhi Chat – AI-Powered Digital Safety Chat

**Connect freely. Communicate safely.**

CyberSakhi Chat is an AI-based digital safety chat application developed to help users identify potentially harmful or suspicious messages during online communication.

The project focuses on improving awareness of cyberbullying, abusive communication and suspicious messages through machine learning-based message analysis and safety guidance.

Women and students are the primary target users, although the concept can benefit anyone who faces online communication risks.

## Problem Statement

Online harassment, cyberbullying and suspicious messages can affect people's confidence and digital safety. Many users may not recognise warning signs in online conversations.

CyberSakhi Chat explores how AI-based message analysis can help users recognise potentially risky communication and make more informed decisions.

## Key Features

- User registration and login.
- Private messaging between users.
- Group messaging.
- AI-based message risk detection.
- Colour-coded risk warnings for selected messages.
- Normal messages can be displayed without unnecessary warnings.
- Need Help section for digital safety guidance.
- Hindi and English communication support.

## AI and Machine Learning Models

The project includes the following evaluated machine learning models:

| Model | Test Records | Accuracy |
|---|---:|---:|
| Cyberbullying Detection | 3,410 | 91.55% |
| Combined SMS Spam Detection | 1,142 | 98.16% |
| Email Spam Detection | 574 | 98.78% |

These results come from separate test datasets and evaluation scripts. They should not be interpreted as a single overall accuracy score for the chat application.

The phishing model was explored separately and is not currently integrated into the chat application.

## Testing and Evaluation

The `Testing_and_Evaluation` folder contains:

- Model performance metrics.
- Testing methodology.
- Evaluation results in CSV format.
- Confusion matrices for all three evaluated models.

These documents provide evidence of model testing and help identify areas where predictions can be improved.

## Technology Used

- Python
- Streamlit
- Machine Learning
- Scikit-learn
- TF-IDF
- Pandas
- SQLite
- GitHub
  
## Live Application

You can access the deployed CyberSakhi Chat application here:

**[Open CyberSakhi Chat – Live Website](https://cybersakhi-ai-pka9mseb75pyaung7tc6ax.streamlit.app/)**

The application is hosted using Streamlit Community Cloud. Open the link in your browser to explore the prototype


## How to Run the Project Locally

1. Clone or download this repository.
2. Open the project folder in a terminal.
3. Install the required dependencies:

   `pip install -r requirements.txt`

4. Run the application:

   `python -m streamlit run chat_app_v2.py`

5. Open the local URL displayed in the terminal.

## Project Demonstration

Watch the project demonstration:

[CyberSakhi Chat – Project Demo](https://youtu.be/Ku2tnignhBQ)

## Limitations

- AI predictions are not always correct.
- Some harmful messages may not be detected.
- Some harmless messages may receive warnings.
- Detection performance depends on the training data and message context.
- The current application is a prototype and should not be treated as a complete online safety solution.

## Future Scope

- Improve detection of Hindi, English and mixed-language messages.
- Expand testing with more diverse datasets.
- Explore detection of harmful images and other forms of media.
- Develop preventive warnings before harmful content is sent.
- Explore integration with other communication platforms.
- Develop the planned analytics dashboard.

## Project Goal

The goal of CyberSakhi Chat is to explore how accessible AI technology can support safer, more informed and responsible digital communication.

Project:CyberSakhi Chat
