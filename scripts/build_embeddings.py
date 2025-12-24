import os
from sentence_transformers import SentenceTransformer
import chromadb

model = SentenceTransformer("all-MiniLM-L6-v2")
chroma = chromadb.PersistentClient(path="./vector_db")
collection = chroma.get_or_create_collection("leyes")

BASE_PATH = "./processed"

for file in os.listdir(BASE_PATH):
    with open(f"{BASE_PATH}/{file}", "r", encoding="utf8") as f:
        text = f.read()

    chunks = text.split(".")
    for i, chunk in enumerate(chunks):
        collection.add(
            ids=[f"{file}-{i}"],
            documents=[chunk]
        )

print("Base legal indexada correctamente")
