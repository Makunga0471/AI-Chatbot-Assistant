import re
from datetime import datetime

def normalize(text):
    return re.sub(r"\s+", " ", text.lower().strip())

def get_response(message):
    text = normalize(message)

    if any(w in text for w in ["hello", "hi", "hey", "good morning", "good afternoon"]):
        return "Hello! I'm your AI Chatbot Assistant. How can I help you today?"
    if "who are you" in text or "what are you" in text or "your name" in text:
        return "I am a simple local AI Chatbot Assistant built with Python, Flask, basic NLP, HTML, CSS, and JavaScript."
    if "help" in text or "what can you do" in text:
        return "I can answer simple questions about Python, Flask, NLP, REST APIs, and basic conversation."
    if "thank" in text:
        return "You're welcome! I'm happy to help."
    if "python" in text:
        return "Python is a high-level programming language commonly used for web development, automation, data analysis, and artificial intelligence."
    if "flask" in text or "rest api" in text or "restful api" in text:
        return "Flask is a lightweight Python web framework. In this project it provides the REST API backend."
    if "nlp" in text or "natural language processing" in text:
        return "NLP means Natural Language Processing. It allows software to process and interpret human language."
    if "time" in text:
        return "The local server time is " + datetime.now().strftime("%H:%M:%S") + "."
    if "date" in text or "today" in text:
        return "Today's local date is " + datetime.now().strftime("%d %B %Y") + "."
    if "how are you" in text:
        return "I'm running well! Thanks for asking."
    if "bye" in text or "goodbye" in text:
        return "Goodbye! Have a great day."

    return "I don't have a specific answer for that yet. Try asking me about Python, Flask, NLP, REST APIs, or what I can do."
