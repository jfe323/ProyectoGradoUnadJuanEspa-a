# app/bot_init.py
from telegram.ext import Application
from .config import BOT_TOKEN

def create_bot():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN no configurado. Revisa tu .env")
    application = Application.builder().token(BOT_TOKEN).build()
    return application
