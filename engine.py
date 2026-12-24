
import os
import json
import urllib.request
import urllib.error

# ANZ AI ENGINE
# Open-source model through Ollama
# No paid API key required

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://127.0.0.1:11434"
)

MODEL_NAME = "qwen2.5:3b"


def check_engine():
    try:
        url = OLLAMA_URL.rstrip("/") + "/api/tags"

        with urllib.request.urlopen(url, timeout=5) as response:
            return response.status == 200

    except Exception:
        return False


def chat_with_anz(messages):

    url = OLLAMA_URL.rstrip("/") + "/api/chat"

    payload = {
        "model": MODEL_NAME,
        "messages": messages,
        "stream": False
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            request, timeout=120
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

            return result["message"]["content"]

    except urllib.error.URLError:
        return (
            "ANZ AI Engine is not connected. "
            "Please start the self-hosted AI model."
        )

    except Exception as error:
        return f"ANZ AI Error: {error}"
        
