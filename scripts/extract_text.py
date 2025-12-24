from pypdf import PdfReader
import os

DATA_PATH = "./data"
OUTPUT_PATH = "./processed"

os.makedirs(OUTPUT_PATH, exist_ok=True)

for file in os.listdir(DATA_PATH):
    if file.endswith(".pdf"):
        reader = PdfReader(f"{DATA_PATH}/{file}")
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"

        with open(f"{OUTPUT_PATH}/{file}.txt", "w", encoding="utf8") as f:
            f.write(text)

print("Textos extraídos correctamente")
