# app/keyboards/catalog_menu.py
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def catalog_inline_keyboard():
    keyboard = [
        [InlineKeyboardButton("Chatbot Básico", callback_data="prod_basic")],
        [InlineKeyboardButton("Chatbot de Ventas", callback_data="prod_sales")],
        [InlineKeyboardButton("Chatbot WhatsApp Business", callback_data="prod_whatsapp")],
        [InlineKeyboardButton("Chatbot Premium con IA", callback_data="prod_premium")],
        [InlineKeyboardButton("Chatbot Ultra IA 2025", callback_data="prod_ultra")],
        [InlineKeyboardButton("Volver al menú", callback_data="back_main")]
    ]
    return InlineKeyboardMarkup(keyboard)