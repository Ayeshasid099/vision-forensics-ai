# 🔍 VisionForensics AI

VisionForensics AI is a Flask-based web application that uses locally hosted Vision Language Models (VLMs) through Ollama to analyze uploaded images and generate structured observations. The application allows users to upload an image, select an available vision model, and receive AI-generated analysis in a concise JSON format.

---

## 🚀 Features

- Upload and analyze images through a simple web interface
- Supports multiple locally installed Ollama vision models
- Automatic image validation and preprocessing
- Image resizing for faster inference
- Structured JSON output
- Displays processing time for each analysis
- Lightweight Flask backend

---

## 🛠️ Technologies Used

- Python
- Flask
- Ollama
- Requests
- Pillow (PIL)
- HTML
- CSS

---

## 📂 Project Structure

```
VisionForensics-AI/
│
├── app.py
├── ollama_helper.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── static/
│   └── index.html
│
├── uploads/
│   └── .gitkeep
│
└── utils/
    └── image_preprocess.py
```

---

## ⚙️ How It Works

1. Upload an image.
2. Select one of the available Ollama vision models.
3. The application validates the uploaded image.
4. The image is resized for faster processing.
5. The selected vision model analyzes the image.
6. Results are displayed as structured JSON.

---

## 📋 Analysis Output

The model generates a structured response containing information such as:

- Suspicious Items
- Inconsistencies
- Scene Summary
- Possible Next Event
- Hidden Clues
- Suspicion Score

Example output:

```json
{
  "SUSPICIOUS_ITEMS": [
    "Knife"
  ],
  "INCONSISTENCIES": [
    "Broken window"
  ],
  "BEFORE": "A possible struggle occurred.",
  "NEXT": "The individual may leave the area.",
  "HIDDEN_CLUES": [
    "Footprints",
    "Blood stain"
  ],
  "SUSPICION_SCORE": 82
}
```

---

## ⚙️ Installation

### Clone the repository

```bash
git clone https://github.com/your-username/VisionForensics-AI.git
```

### Navigate to the project folder

```bash
cd VisionForensics-AI
```

### Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 📥 Install Ollama

Download and install Ollama from:

https://ollama.com

Start the Ollama server:

```bash
ollama serve
```

Download one or more supported vision models:

```bash
ollama pull llava:7b
```

or

```bash
ollama pull llava-phi3
```

or

```bash
ollama pull moondream
```

---

## ▶️ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## 📷 Application Workflow

```
Upload Image
      │
      ▼
Image Validation
      │
      ▼
Image Preprocessing
      │
      ▼
Select Vision Model
      │
      ▼
Ollama Analysis
      │
      ▼
Structured JSON Output
```

---

## ⚠️ Limitations

- The quality of analysis depends on the selected vision model.
- Different models may produce different outputs for the same image.
- The application is intended as a proof-of-concept and should not be used for real-world forensic investigations without expert validation.

---

## 🔮 Future Improvements

- Support additional vision-language models
- Improved prompt engineering
- Better visualization of analysis results
- Export reports in PDF format
- Cloud deployment
- History of analyzed images

---

## 👩‍💻 Author

**Ayesha Siddiqha**

Bachelor of Engineering (Artificial Intelligence and Machine Learning)

---

## 📜 License

This project is developed for educational and research purposes.
