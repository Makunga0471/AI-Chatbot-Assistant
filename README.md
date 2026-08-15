# AI Chatbot Assistant

## One-sentence description
The AI Chatbot Assistant is a simple local conversational web application built with Python, Flask, basic NLP techniques, HTML, CSS, and JavaScript that responds to user questions through a REST API.

## Features
- Conversational chat interface
- Basic NLP-style text matching
- Python and Flask explanations
- NLP and REST API explanations
- Local date and time responses
- REST endpoint at `POST /api/chat`
- No API key or cloud AI service required

## Requirements
- Python 3.10+
- Visual Studio Code
- Python extension for VS Code

## Run in VS Code

1. Extract the ZIP and open the `ai-chatbot-assistant` folder in VS Code.
2. Open **Terminal > New Terminal**.
3. Create a virtual environment:
   `python -m venv venv`
4. Activate it on Windows Command Prompt:
   `venv\Scripts\activate`
5. Or PowerShell:
   `venv\Scripts\Activate.ps1`
6. Install Flask:
   `pip install -r requirements.txt`
7. Start the application:
   `python app.py`
8. Open:
   `http://127.0.0.1:5000`

## Stop
Press `Ctrl + C` in the VS Code terminal.

## External connections
The chatbot itself runs locally and does not use an external API, online database, or cloud AI service. Internet is normally only required once to install Flask with pip.

## Project structure
```text
ai-chatbot-assistant/
├── app.py
├── chatbot.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Note
This is an educational AI-style chatbot using local rules/text processing, not a full large-language-model chatbot such as ChatGPT.
