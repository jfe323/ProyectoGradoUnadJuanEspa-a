from telegram import Update
from telegram.ext import ContextTypes

from app.keyboards.main_menu import main_menu_keyboard


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 ¡Hola! Soy el *Asistente PYME*, tu guía para adquirir un chatbot profesional.\n\n"
        "Selecciona una opción del menú:",
        parse_mode="Markdown",
        reply_markup=main_menu_keyboard()
    )
