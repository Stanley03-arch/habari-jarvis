# 🎙️ Habari Jarvis — Swahili Voice Agent

A conversational AI agent that speaks Kiswahili, powered by LiveKit, Groq, and a HuggingFace TTS model. Beautiful frontend inspired by Sarvam Conversational Agents UI.

---

## 🚀 Deploy to Railway

### Option 1: Deploy via Railway CLI

```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

Then set environment variables in the Railway dashboard.

### Option 2: Deploy via GitHub

1. Push this folder to a GitHub repository
2. Go to [railway.app](https://railway.app) → New Project → Deploy from GitHub
3. Select your repo
4. Add environment variables (see below)

---

## ⚙️ Environment Variables

Set these in your Railway project settings:

| Variable | Value |
|---|---|
| `LIVEKIT_URL` | `wss://your-livekit-project.livekit.cloud` |
| `LIVEKIT_API_KEY` | `your-livekit-api-key` |
| `LIVEKIT_API_SECRET` | `your-livekit-api-secret` |
| `GROQ_API_KEY` | `your-groq-api-key` |
| `PORT` | `8080` (Railway sets this automatically) |

---

## 🏗️ Architecture

```
User Browser
    │
    ▼
Flask Web Server (server.py)
    │  ├── GET /          → Serves beautiful frontend UI
    │  ├── POST /api/token → Generates LiveKit JWT token
    │  └── GET /api/health → Health check
    │
    ▼
LiveKit Cloud (WebRTC)
    │
    ▼
Agent Worker (agent.py)
    │
    ├── STT: Groq Whisper (Swahili)
    ├── LLM: Groq Llama 3.3 70B
    └── TTS: Facebook MMS-TTS-SWH (tts_swahili.py)
```

## 🖥️ Services on Railway

Railway will run **two services** from this repo:

1. **Web** (`server.py`) — Flask frontend + token API  
2. **Worker** (`agent.py`) — LiveKit agent that handles voice calls

To run the agent worker separately, create a second Railway service pointing to the same repo with start command:
```
python agent.py start
```

---

## 📦 Tech Stack

- **Frontend**: Vanilla HTML/CSS/JS + LiveKit Client SDK
- **Backend**: Flask + Gunicorn
- **Voice Pipeline**: LiveKit Agents
- **STT**: Groq Whisper Large v3
- **LLM**: Llama 3.3 70B via Groq
- **TTS**: Facebook MMS-TTS-SWH (HuggingFace)
- **VAD**: Silero

---

## 🌍 Language

All agent responses are in **Kiswahili** (Swahili). The UI is also presented in Swahili.
