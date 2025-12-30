AI Career Assistant
This is a comprehensive career development tool built with Streamlit and powered by the Google Gemini API. The application is designed to help job seekers, especially students and interns, optimize their professional presence and prepare for technical roles through AI-driven insights.

Core Features
1. Resume Analysis and ATS Scoring The tool evaluates PDF resumes against specific job descriptions. It provides a detailed ATS (Applicant Tracking System) compatibility score and breaks down the evaluation into strengths and specific areas for improvement. It also identifies missing keywords that are crucial for passing automated filters.

2. Cover Letter Generation Users can generate personalized cover letters that bridge the gap between their academic projects and the requirements of a specific job role. The AI ensures the tone is professional while highlighting technical expertise in frameworks like React, Django, and Python.

3. Interview Preparation The assistant generates tailored interview questions based on the user's specific project history. It categorizes these into:

Technical Questions: Probing deep into project architecture (e.g., Blockchain or ML systems).

Behavioral Questions: Using the STAR method to help users articulate their problem-solving experiences.

Situational Questions: Testing real-world debugging and environment-handling logic.

Technical Stack
Frontend: Streamlit

Language: Python

AI Engine: Google Gemini API

Document Processing: PyPDF2 or similar PDF parsing libraries

Environment Management: Python-dotenv

Installation and Setup
Clone this repository to your local machine.

Install the required dependencies:

Plaintext

pip install streamlit google-generativeai python-dotenv
Create a file named .env in the root directory.

Add your Gemini API Key to the file:

Plaintext

GEMINI_API_KEY=your_actual_key_here
Run the application:

Plaintext

streamlit run app.py
Project Context
This project was developed to assist students in transitioning from academic learning to professional environments by providing a "Resume Roaster" and interview coach that understands modern full-stack and AI development workflows.