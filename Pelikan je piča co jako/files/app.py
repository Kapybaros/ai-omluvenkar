from flask import Flask, request, jsonify, render_template
import requests
import os

app = Flask(__name__)

# Ollama runs as a separate service in Docker Compose.
# We use the service name "ollama" as the hostname.
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://ollama:11434")
MODEL_NAME = os.environ.get("MODEL_NAME", "phi3")

SYSTEM_PROMPT = """You are a formal school secretary who writes polite, professional excuse letters.
When given a casual student excuse, rewrite it into a formal letter addressed to a teacher.
The letter should be respectful, brief (3-4 sentences), and written in third person.
Start with 'Dear Teacher,' and end with 'Yours sincerely, Parent/Guardian.'
Do not add any extra commentary — only output the letter itself."""


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()
    casual_excuse = data.get("excuse", "").strip()

    if not casual_excuse:
        return jsonify({"error": "No excuse provided."}), 400

    prompt = f"Student's casual excuse: \"{casual_excuse}\"\n\nPlease write the formal excuse letter:"

    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": MODEL_NAME,
                "prompt": prompt,
                "system": SYSTEM_PROMPT,
                "stream": False,
            },
            timeout=120,  # local LLMs can be slow, give it 2 minutes
        )
        response.raise_for_status()
        result = response.json()
        letter = result.get("response", "").strip()
        return jsonify({"letter": letter})

    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Cannot connect to Ollama. Is it running?"}), 503
    except requests.exceptions.Timeout:
        return jsonify({"error": "Ollama took too long to respond. Try again."}), 504
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=True)
