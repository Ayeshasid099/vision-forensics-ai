import base64
import requests
import json


OLLAMA_URL = "http://localhost:11434/api/generate"


def run_ollama_image(model_name, image_path, prompt):
    # Convert image → base64
    with open(image_path, "rb") as f:
        img_b64 = base64.b64encode(f.read()).decode()

    payload = {
        "model": model_name,
        "prompt": prompt,
        "images": [img_b64]       # base64 — required in Windows 0.12.x
    }

    resp = requests.post(OLLAMA_URL, json=payload, stream=False)

    if resp.status_code != 200:
        raise RuntimeError(f"Ollama error: {resp.text}")

    # Response is streamed in chunks; combine into one string
    final_text = ""
    for line in resp.text.splitlines():
        try:
            data = json.loads(line)
            if "response" in data:
                final_text += data["response"]
        except:
            continue

    return final_text.strip()


def list_local_models():
    resp = requests.get("http://localhost:11434/api/tags")
    data = resp.json()
    models = [m["name"] for m in data.get("models", [])]
    return models