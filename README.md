# AI-Generated-Portfolio-Website-from-Resume

Overview

This project is an AI-powered application that automatically converts a resume into a professional, responsive portfolio website. It leverages generative AI to parse user input, structure content, and generate clean HTML, CSS, and JavaScript code within seconds.

Features

Converts resume or project descriptions into a portfolio website

Generates responsive HTML, CSS, and JavaScript automatically

Simple and intuitive Streamlit user interface

Downloads complete website files as a ZIP package

Eliminates manual website development effort

Tech Stack

Python

Streamlit

LangChain

Google Gemini API

HTML, CSS, JavaScript

ZIP file automation

How It Works

User provides resume or portfolio details through the Streamlit interface

The AI model processes the input and generates structured website code

HTML, CSS, and JavaScript files are created automatically

All files are bundled into a downloadable ZIP file

Installation
pip install streamlit langchain-google-genai python-dotenv

Environment Setup

Create a .env file and add:

gemini=YOUR_GOOGLE_API_KEY

Run the Application
streamlit run main.py

Project Structure
├── main.py
├── index.html
├── style.css
├── script.js
├── website.zip
├── README.md

Use Cases

Personal portfolio creation

Resume to website automation

AI-driven web development learning

Rapid portfolio deployment for job applications

Future Enhancements

Resume PDF parsing

Multi-theme website support

Deployment to GitHub Pages or Netlify

Database-backed project management

Acknowledgements

This project was developed as part of hands-on learning in AI automation and web application development, with guidance and support from mentors and the learning community at Innomatics Research Labs.

Author

Vennela Samala
Aspiring Data Scientist | AI & Automation Enthusiast
