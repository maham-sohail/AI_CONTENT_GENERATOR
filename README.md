# AI Content Generator

An AI-powered content generation application built with Python, Streamlit, and Groq API.

## About the Project

AI Content Generator is a simple web application that helps users generate different types of written content using Artificial Intelligence.

Users can enter a topic, select the type of content they want, choose a writing tone, specify their target audience, and select the desired content length.

The application uses a Large Language Model (LLM) through the Groq API to generate content based on the user's instructions.

## Features

- **Multiple Content Types:** Generate blog posts, Instagram captions, emails, and product descriptions.
- **Custom Topics:** Enter any topic for content generation.
- **Tone Selection:** Choose Professional, Friendly, Casual, or Creative.
- **Target Audience:** Specify who the content is intended for.
- **Content Length:** Select Short, Medium, or Long.
- **AI-Powered Generation:** Generate content using an LLM through Groq API.
- **Copy Content:** Copy generated text using the built-in copy option.
- **Error Handling:** Displays error messages when something goes wrong.

## Technologies Used

- Python – Main programming language.
- Streamlit – Web application interface.
- Groq API – Connects the application to an AI language model.
- LLM – Generates content based on user prompts.
- python-dotenv – Loads the API key securely from environment variables.
- Git and GitHub – Version control and project hosting.

## How It Works

The application follows this process:

1. User enters their content requirements.
2. A reusable prompt template is created using the user's inputs.
3. The prompt is sent to the selected language model through Groq API.
4. The LLM generates the requested content.
5. The generated content is displayed in the Streamlit application.

## Project Structure

```text
AI_CONTENT_GENERATOR/
│
├── main.py
├── requirements.txt
├── .gitignore
├── .env
└── .venv/
```

**Note:** The `.env` file contains the API key and should never be uploaded to GitHub. The `.venv` folder contains the virtual environment and is also excluded from Git.

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_LINK
```

### 2. Open the project folder

```bash
cd AI_CONTENT_GENERATOR
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install required libraries

```bash
pip install -r requirements.txt
```

### 6. Configure the API key

Create a `.env` file in the project folder and add:

```text
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own Groq API key. Never share or upload this key.

### 7. Run the application

```bash
streamlit run main.py
```

The application will open in your web browser.

## Project Objective

The main objective of this project is to demonstrate how Python applications can interact with Large Language Models through APIs and reusable prompt templates to generate useful content.

## Author

Developed as part of the Bano Qabil AI project.