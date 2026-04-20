# LexBot – AI Legal Chatbot (Gemini Version)
### NLP Subject Project | Powered by Google Gemini (Free)

---

## How to Get Your FREE Gemini API Key

1. Go to https://aistudio.google.com
2. Sign in with your Google account
3. Click "Get API Key" → "Create API key"
4. Copy the key (looks like: AIzaSy...)
No credit card needed!

---

## Setup & Run (Step by Step)

### Step 1 – Make sure Python is installed
```
python --version   ← should be 3.8 or higher
```

### Step 2 – Open terminal, go to project folder
```bash
cd legal_chatbot_gemini
```

### Step 3 – Create virtual environment
```bash
python -m venv venv
```

### Step 4 – Activate it
```bash
# Windows:
venv\Scripts\activate

# Mac / Linux:
source venv/bin/activate
```

### Step 5 – Install packages
```bash
pip install -r requirements.txt
```

### Step 6 – Add your API key
Create a file named `.env` in the project folder and add:
```
GEMINI_API_KEY=AIzaSy_your_key_here
```

### Step 7 – Run the app
```bash
python app.py
```

### Step 8 – Open in browser
Go to: http://localhost:5000

---

## Project Structure
```
legal_chatbot_gemini/
├── app.py               ← Flask backend with Gemini API
├── requirements.txt     ← Dependencies
├── .env.example         ← API key template
├── .env                 ← Your API key (you create this)
└── templates/
    └── index.html       ← Chat UI
```

## NLP Concepts Used (for your report)
- Prompt Engineering – System prompt shapes bot behavior
- Context Management – Full conversation history passed each turn
- Intent Classification – LLM routes legal topic queries
- Named Entity Recognition – Identifies law sections, legal terms
- Text Generation – Structured, formatted legal responses

## Tech Stack
- Backend: Python 3, Flask
- AI Model: Google Gemini 1.5 Flash (free)
- Frontend: HTML, CSS, Vanilla JavaScript
- Session: Flask server-side sessions
