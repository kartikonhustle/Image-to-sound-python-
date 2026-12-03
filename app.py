
from PIL import Image
from gtts import gTTS
from pytesseract import image_to_string
import pytesseract
import tkinter as tk
from tkinter import filedialog

pytesseract.pytesseract.tesseract_cmd = r"E:\Tesseract-OCR\tesseract.exe"

def image_to_sound(path_to_image):
    try:
        print("Reading image...", flush=True)

        loaded_image = Image.open(path_to_image)
        decoded_text = image_to_string(loaded_image)
        cleaned_text = " ".join(decoded_text.split())

        if not cleaned_text:
            print("No text found in image!")
            return False

        print("Extracted text:", cleaned_text)
        print("Generating audio...", flush=True)

        sound = gTTS(cleaned_text, lang="en", timeout=(5, 15))
        sound.save("sound.mp3")

        print("Audio generated successfully!")
        print("Saved as sound.mp3")
        return True

    except Exception as bug:
        print("Error:", bug)
        return False

if __name__ == "__main__":

    root = tk.Tk()
    root.withdraw()

    image_path = filedialog.askopenfilename(
        title="Select an Image",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png")
        ]
    )

    if image_path:
        image_to_sound(image_path)
    else:
        print("No image selected.")

    root.destroy()