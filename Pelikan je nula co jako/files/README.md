# 📝 AI Omluvenkář — Setup Guide

A mini school project: a web app that turns casual student excuses into
formal excuse letters using a local LLM (Ollama), Flask, and Docker.

---

## Project Structure

```
ai-excuse-generator/
├── app.py                  # Flask backend
├── requirements.txt        # Python dependencies
├── Dockerfile              # How to build the Flask container
├── docker-compose.yml      # Spins up Flask + Ollama together
└── templates/
    └── index.html          # The web UI
```

---

## Step-by-Step Setup

### 1. Make sure Docker is installed
```bash
docker --version
docker compose version
```

### 2. Start everything with Docker Compose
From inside the project folder:
```bash
docker compose up --build
```
This will:
- Build the Flask container
- Pull the official Ollama image
- Start both services on a shared network

### 3. Download the AI model (one-time step)
Ollama needs to download the model the first time.
Open a **new terminal** while the containers are running:

```bash
# For phi3 (smaller, faster, recommended for beginners):
docker exec ollama ollama pull phi3

# OR for llama3 (smarter but larger):
docker exec ollama ollama pull llama3
```
Wait for the download to finish (can take a few minutes).

### 4. Set up local DNS (optional but cool)
To access the app via `http://tobik.skola.test:5005`, add this line to
your `/etc/hosts` file on your Ubuntu VM:

```
127.0.0.1   tobik.skola.test
```

Edit with: `sudo nano /etc/hosts`

### 5. Open the app
Visit in your browser:
```
http://tobik.skola.test:5005
```
or simply:
```
http://localhost:5005
```

---

## Usage
1. Type your casual excuse into the text box  
   *(e.g. "I overslept because I was gaming all night")*
2. Click **Generate Formal Letter**
3. Wait a few seconds for the LLM to respond
4. Copy the formal letter and hand it to your teacher 😄

---

## Stopping the app
```bash
docker compose down
```

## Switching the model
Edit `docker-compose.yml` and change:
```yaml
- MODEL_NAME=phi3
```
to `llama3` (or any other model you pulled).

---

## How it works (for your report)

```
Browser (index.html)
    │  POST /generate  {"excuse": "..."}
    ▼
Flask app (app.py) on port 5005
    │  POST http://ollama:11434/api/generate
    ▼
Ollama service (local LLM)
    │  returns generated text
    ▼
Flask → JSON response → Browser displays the letter
```

Both services run inside Docker containers connected by a private
bridge network called `excuse_net`. They can reach each other by
service name (`ollama`, `web`) — no IP addresses needed.
