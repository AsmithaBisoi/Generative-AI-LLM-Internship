# AI Writing Assistant

## Project Overview
AI Writing Assistant is a Python-based application powered by the Groq API. It helps users generate different types of written content using customized AI prompt templates.

## Features
1. Blog Writing – Generates informative blog articles.
2. Email Drafting – Creates professional emails.
3. Code Explanation – Explains programming code in simple language.
4. Social Media Posts – Generates engaging social media content.

## Technologies Used
- Python
- Groq API
- Python-dotenv
- GPT-OSS-20B

## Key Features
- Multiple prompt templates
- Temperature control
- Secure API key management using environment variables
- Interactive terminal-based application

## Installation

Install the required packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` and add your Groq API key.

## Run the Application

```bash
python app.py
```

## Testing
All four functionalities were successfully tested:
- Blog Writing
- Email Drafting
- Code Explanation
- Social Media Posts

## Security
The actual API key is stored locally in `.env` and should never be uploaded to GitHub.