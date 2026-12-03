# 🖼️ Image to Sound Converter

A Python-based application that converts text from images into speech audio. It uses **OCR (Optical Character Recognition)** to extract text from images and **Text-to-Speech (TTS)** technology to generate an audio file.

## 🚀 Features

- Extracts text from images using Tesseract OCR.
- Converts extracted text into speech.
- Generates MP3 audio files.
- Supports image selection from the computer.
- Simple and easy-to-use Python application.
- Handles errors during image processing and audio generation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tesseract OCR | Text extraction from images |
| Pytesseract | Python interface for Tesseract |
| Pillow (PIL) | Image processing |
| gTTS | Text-to-speech conversion |
| Tkinter | File selection interface |

## 📁 Project Structure

```text
Image-to-Sound-Python/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/image-to-sound-python-.git
```

### 2. Open the Project Folder

```bash
cd image-to-sound-python-
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6. Install Tesseract OCR

Download and install Tesseract OCR for Windows:

https://github.com/UB-Mannheim/tesseract/wiki

Update the Tesseract executable path in `app.py` according to your installation location.

Example:

```python
pytesseract.pytesseract.tesseract_cmd = r"E:\Tesseract-OCR\tesseract.exe"
```

## ▶️ How to Run

Run the following command:

```bash
python app.py
```

1. Select an image from your computer.
2. The application extracts text from the image.
3. Extracted text is converted into speech.
4. An MP3 audio file is generated and saved in the project directory.

## 📦 Requirements

All required Python packages are listed in `requirements.txt`.

Tesseract OCR must be installed separately.

## 🔮 Future Improvements

- Support for multiple image formats.
- Multiple language support.
- Better graphical user interface.
- Adjustable speech speed and voice options.
- Support for PDF text extraction.

## 👨‍💻 Author

**Kartik**

GitHub: kartikonhustle

---

⭐ If you find this project useful, consider giving it a star!
