import os
import uuid
import time
import json
from flask import Flask, request, jsonify, send_from_directory
from ollama_helper import run_ollama_image, list_local_models
from utils.image_preprocess import validate_and_prepare
from PIL import Image

# --- Config ---
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

app = Flask(__name__, static_folder="static", static_url_path="/static")
DEFAULT_MODEL = "llava:7b"   # your installed model

# --- Short structured prompt ---
FORENSIC_PROMPT = """
You are VisionForensics AI. Analyze the image and return a concise, structured JSON with only the essential info:
{
  "SUSPICIOUS_ITEMS": ["item1","item2"],
  "INCONSISTENCIES": ["note1","note2"],
  "BEFORE": "short narrative",
  "NEXT": "short prediction",
  "HIDDEN_CLUES": ["clue1","clue2","clue3"],
  "SUSPICION_SCORE": 0-100
}
Keep everything minimal. Do not write long paragraphs or markdown.
"""

# --- Helper: resize image ---
def resize_image(path, max_size=512):
    img = Image.open(path).convert("RGB")
    img.thumbnail((max_size, max_size))  # keeps aspect ratio
    img.save(path)

# --- Routes ---
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/models", methods=["GET"])
def models():
    models = list_local_models()
    return jsonify({"available_models": models})


@app.route("/analyze", methods=["POST"])
def analyze():
    # ------ FILE CHECK ------
    if "image" not in request.files:
        return jsonify({"error": "No image file provided."}), 400

    f = request.files["image"]
    if f.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # ------ SAVE FILE ------
    ext = os.path.splitext(f.filename)[1] or ".jpg"
    filename = f"{uuid.uuid4().hex}{ext}"
    path = os.path.join(UPLOAD_DIR, filename)
    f.save(path)

    # ------ VALIDATE IMAGE (OPTIONAL) ------
    try:
        validate_and_prepare(path)
    except Exception:
        return jsonify({"error": "Invalid or corrupt image."}), 400

    # ------ RESIZE IMAGE FOR FASTER PROCESSING ------
    try:
        resize_image(path, max_size=512)
    except Exception:
        return jsonify({"error": "Failed to resize image."}), 500

    # ------ MODEL ------
    model = request.args.get("model", DEFAULT_MODEL)

    # ------ RUN OLLAMA ------
    start = time.time()
    try:
        raw_output = run_ollama_image(model, path, FORENSIC_PROMPT)

        # ------ CLEAN OUTPUT ------
        cleaned = raw_output.strip()
        # Remove possible markdown fences
        if cleaned.startswith("json"):
            cleaned = cleaned[len("json"):].strip()
        if cleaned.endswith("```"):
            cleaned = cleaned[:-3].strip()

        # ------ PARSE JSON ------
        try:
            output = json.loads(cleaned)
        except Exception:
            output = {"error": "Could not parse model output", "raw_output": raw_output}

    except Exception as e:
        return jsonify({"error": str(e)}), 500

    elapsed = time.time() - start

    # ------ RESPONSE ------
    return jsonify({
        "filename": filename,
        "model_used": model,
        "output": output,
        "processing_time_sec": round(elapsed, 2)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)