from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = "http://127.0.0.1:8000/ask"

async def start(update: Update, context):
    await update.message.reply_text("Soy tu asistente legal. Pregúntame algo.")

async def chat(update: Update, context):
    question = update.message.text
    
    try:
        resp = requests.post(API_URL, params={"question": question})
        data = resp.json()
        await update.message.reply_text(data.get("respuesta", "No recibí respuesta del servidor"))
    except Exception as e:
        await update.message.reply_text("Error consultando el servidor 😢")

app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

app.run_polling()
