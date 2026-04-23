# 🦙 Ollama Chatbot

A sleek, local AI chatbot powered by [Ollama](https://ollama.com) with a beautiful dark web UI — fully private, no internet required.

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?logo=flask)
![Ollama](https://img.shields.io/badge/Ollama-Local_AI-orange)
![License](https://img.shields.io/badge/License-MIT-purple)

---

## ✨ Features

- 🔒 **100% local** — no data leaves your machine
- ⚡ **Streaming responses** — tokens appear in real-time
- 🎨 **Beautiful UI** — dark theme with markdown & syntax highlighting
- 🔄 **Model switcher** — switch models from the UI
- 📋 **Code copy** — one-click copy for code blocks
- 💬 **Conversation history** — multi-turn context awareness
- 🟢 **Health indicator** — live Ollama connection status

---

## 📁 Folder Structure

```
ollama-chatbot/
├── app.py               # Flask backend (routes + Ollama streaming)
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore
├── README.md
└── templates/
    └── index.html       # Full UI (HTML + CSS + JS, single file)
```

---

## 🚀 How to Run

### 1. Install Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows → https://ollama.com/download
```

### 2. Pull a model

```bash
ollama pull llama3.2        # recommended (~2 GB)
# or
ollama pull mistral
ollama pull phi3
```

### 3. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/ollama-chatbot.git
cd ollama-chatbot
```

### 4. Create virtual environment & install deps

```bash
python -m venv venv

# Activate
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

pip install -r requirements.txt
```

### 5. Run the app

```bash
python app.py
```

Open → **http://127.0.0.1:5000** in your browser 🎉

---

## ⚙️ Configuration

Edit the top of `app.py`:

```python
OLLAMA_BASE_URL = "http://localhost:11434"   # Ollama server URL
DEFAULT_MODEL   = "llama3.2"                  # Default model
```

---

## 🛠 Troubleshooting

| Issue | Fix |
|-------|-----|
| `Connection refused` | Run `ollama serve` in a terminal |
| Model not found | Run `ollama pull <model-name>` |
| Port 5000 in use | Change `port=5000` in `app.py` |

---

## 📜 License

MIT — free to use, modify, and share.
