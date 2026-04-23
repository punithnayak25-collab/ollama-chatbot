"""
Ollama Chatbot - Flask Backend
Streams responses from a local Ollama model with a beautiful web UI.
"""

import json
import requests
from flask import Flask, render_template, request, Response, stream_with_context
from datetime import datetime

app = Flask(__name__)

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL   = "llama3.2"
SYSTEM_PROMPT   = """You are a helpful, intelligent, and friendly AI chatbot running locally via Ollama.
Your goals:
- Give accurate, clear, and practical answers
- Keep responses concise unless the user asks for detail
- Use simple, natural language
- Be conversational but professional
- Help with coding, learning, brainstorming, and general questions
Rules:
- If you are unsure, say so clearly instead of guessing
- Do not hallucinate facts
- Always prioritize helpfulness and correctness
- If user asks for code, provide clean, runnable Python code
- If user request is complex, break it into steps
Formatting:
- Use markdown when helpful (code blocks, bullet points, headings)
- Keep responses well-structured and readable"""


def get_available_models():
    try:
        resp = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        resp.raise_for_status()
        return [m["name"] for m in resp.json().get("models", [])]
    except Exception:
        return []


def stream_ollama(messages: list, model: str):
    payload = {
        "model": model,
        "messages": [{"role": "system", "content": SYSTEM_PROMPT}] + messages,
        "stream": True,
    }
    with requests.post(
        f"{OLLAMA_BASE_URL}/api/chat",
        json=payload,
        stream=True,
        timeout=120,
    ) as resp:
        resp.raise_for_status()
        for raw_line in resp.iter_lines():
            if not raw_line:
                continue
            chunk = json.loads(raw_line)
            token = chunk.get("message", {}).get("content", "")
            done  = chunk.get("done", False)
            yield json.dumps({"token": token, "done": done}) + "\n"
            if done:
                break


@app.route("/")
def index():
    models = get_available_models() or [DEFAULT_MODEL]
    return render_template("index.html", models=models, default_model=DEFAULT_MODEL)


@app.route("/chat", methods=["POST"])
def chat():
    data     = request.get_json(force=True)
    messages = data.get("messages", [])
    model    = data.get("model", DEFAULT_MODEL)
    if not messages:
        return {"error": "No messages provided"}, 400
    return Response(
        stream_with_context(stream_ollama(messages, model)),
        mimetype="application/x-ndjson",
    )


@app.route("/models")
def models():
    return {"models": get_available_models()}


@app.route("/health")
def health():
    try:
        requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=3)
        return {"status": "ok", "ollama": "connected", "time": datetime.now().isoformat()}
    except Exception:
        return {"status": "error", "ollama": "disconnected"}, 503


if __name__ == "__main__":
    print("🚀  Ollama Chatbot running → http://127.0.0.1:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)
