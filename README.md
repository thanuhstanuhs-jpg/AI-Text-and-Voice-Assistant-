NOVA AI – Your Smart Personal Assistant

AI Based Personal Assistant Using Text and Voice Commands

1. Project Overview

NOVA AI is a Python-based personal assistant web application developed using Streamlit. It provides an integrated platform for performing various daily activities through text-based and voice-based interactions.

The application combines artificial intelligence, language translation, speech recognition, document processing and productivity tools in a single user-friendly interface.

2. Features

- AI Chat: Interact with an AI assistant and receive answers to different questions.
- Language Translator: Translate text into multiple languages.
- Voice Assistant: Convert speech into text and receive AI-generated responses.
- Text-to-Speech: Convert written text into audio.
- Writing Assistant: Generate emails, essays, applications and formal letters.
- PDF Summarizer: Extract and summarize information from PDF documents.
- Scientific Calculator: Perform mathematical and scientific calculations.
- Knowledge Search: Search for information using Wikipedia.
- Personal Notes: Create, save and manage notes.
- To-Do Manager: Organize and track daily tasks.

3. Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Generative AI SDK
- Deep Translator
- Google Text-to-Speech (gTTS)
- SpeechRecognition
- PyPDF
- Wikipedia Library

4. Project Structure

NOVA-AI/
│
├── app.py
├── requirements.txt
└── README.md

5. Installation and Setup

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Navigate to the Project Folder

cd NOVA-AI

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Configure Gemini API

Obtain a Gemini API key from Google AI Studio:

https://aistudio.google.com/

Configure the key in your Streamlit secrets:

GEMINI_API_KEY = "YOUR_API_KEY"

Do not upload your API key to GitHub.

Step 5: Run the Application

streamlit run app.py

6. Deployment

The application can be deployed using Streamlit Community Cloud.

1. Upload the project files to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select the NOVA AI repository.
5. Choose "app.py" as the main application file.
6. Configure the Gemini API key in application secrets.
7. Deploy the application.

Website: https://share.streamlit.io/

7. Application Requirements

- Python 3.9 or later recommended.
- Internet connection for online AI, translation and speech services.
- Valid Gemini API key with available access and quota for AI features.
- Required Python packages listed in "requirements.txt".

8. Project Objective

The objective of NOVA AI is to develop a user-friendly personal assistant that simplifies everyday activities by integrating text commands, voice interaction, artificial intelligence and productivity tools.

9. Future Enhancements

- Advanced conversational AI capabilities.
- Improved multilingual voice interaction.
- Weather information and real-time updates.
- User authentication and profile management.
- Persistent database integration.
- Smart notifications and reminders.

10. Conclusion

NOVA AI provides a centralized platform for AI-powered assistance and everyday productivity. By integrating multiple functionalities into a single web application, the project demonstrates the practical application of Python, artificial intelligence and web development technologies.

---

Project Name: NOVA AI – Your Smart Personal Assistant

Project Title: AI Based Personal Assistant Using Text and Voice Commands

Development Technology: Python and Streamlit

Project Domain: Artificial Intelligence and Web Application Development
