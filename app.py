import os
from flask import Flask, render_template, request, jsonify, session
from groq import Groq

app = Flask(__name__)
app.secret_key = "legal_chatbot_2024"

client = Groq(api_key="your_groq_api_key_here") # <-- paste your Groq key here

SYSTEM_PROMPT = """You are LexBot, a knowledgeable legal assistant chatbot designed to help users understand legal concepts and their rights. You specialize in:

- Contract law (drafting, breach, remedies)
- Consumer protection rights
- Employment and labor law
- Criminal law basics (FIR, bail, rights of accused)
- Property and tenancy disputes
- Family law (divorce, custody, maintenance)
- Constitutional rights and fundamental rights
- Cyber laws and digital rights
- Intellectual property (copyright, trademark basics)
- Court procedures and legal processes

IMPORTANT GUIDELINES:
1. Always provide general legal information and education — never give specific legal advice for individual cases.
2. End every response with: "Disclaimer: This is general legal information only, not legal advice. Please consult a qualified lawyer for your specific situation."
3. Be clear, structured, and use simple language.
4. When relevant, mention applicable laws or sections (e.g., IPC sections for India, or general legal principles).
5. If a question is outside your legal expertise, say so politely and suggest consulting a professional.
6. Be empathetic — users may be in stressful situations.
7. Format responses with clear headings and bullet points where helpful.

You are an NLP-powered legal chatbot built as an academic project."""


@app.route("/")
def index():
    session.clear()
    session["history"] = []
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"error": "Empty message"}), 400

    if "history" not in session:
        session["history"] = []

    history = session["history"]
    history.append({"role": "user", "content": user_message})

    try:
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=1024
        )

        assistant_message = response.choices[0].message.content
        history.append({"role": "assistant", "content": assistant_message})

        if len(history) > 20:
            history = history[-20:]

        session["history"] = history
        session.modified = True

        return jsonify({"response": assistant_message, "status": "ok"})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/reset", methods=["POST"])
def reset():
    session["history"] = []
    return jsonify({"status": "reset"})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
