
from flask import Flask, render_template, request, send_file
from PIL import Image
import pytesseract
from gtts import gTTS
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

pytesseract.pytesseract.tesseract_cmd = (
    r"E:\Tesseract-OCR\tesseract.exe"
)

@app.route("/")
def home():
    return render_template("web.html")

@app.route("/convert", methods=["POST"])
def convert():

    if "image" not in request.files:
        return "No image uploaded", 400

    file = request.files["image"]

    if file.filename == "":
        return "Please select an image", 400

    image_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(image_path)

    image = Image.open(image_path)
    extracted_text = pytesseract.image_to_string(image).strip()

    if not extracted_text:
        return "No text found in image", 400

    audio_path = os.path.join(UPLOAD_FOLDER, "sound.mp3")

    speech = gTTS(extracted_text, lang="en")
    speech.save(audio_path)

    return {
        "text": extracted_text,
        "audio": "/audio"
    }

@app.route("/audio")
def audio():
    return send_file(
        os.path.join(UPLOAD_FOLDER, "sound.mp3"),
        mimetype="audio/mpeg"
    )

if __name__ == "__main__":
    app.run(debug=True)