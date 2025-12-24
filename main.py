from fastapi import FastAPI
import chromadb
from sentence_transformers import SentenceTransformer
from openai import OpenAI
from dotenv import load_dotenv
import os
from pathlib import Path

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

print("API:", os.getenv("GROQ_API_KEY"))




app = FastAPI()

chroma = chromadb.PersistentClient(path="./vector_db")
collection = chroma.get_or_create_collection("leyes")
model = SentenceTransformer("all-MiniLM-L6-v2")

@app.get("/")
def home():
    return {"message": "Chatbot Legal Activo"}

@app.api_route("/ask", methods=["GET", "POST"])
def ask(question: str):
    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    contexto = "\n".join(results["documents"][0])

    prompt = f"""
    Eres un asistente legal.
    Responde basado únicamente en el siguiente contexto legal.
    SIEMPRE cita el artículo exacto.

    CONTEXTO:
    {contexto}

    Pregunta: {question}
    """

    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "respuesta": completion.choices[0].message.content,
        "fuentes": results["ids"][0]
    }
