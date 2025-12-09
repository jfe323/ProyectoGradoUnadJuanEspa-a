# app/keyboards/main_menu.py
from telegram import ReplyKeyboardMarkup

def main_menu_keyboard():
    keyboard = [
        ["Ver chatbots disponibles", "¿Qué chatbot necesito?"],
        ["Contacto", "Preguntas frecuentes"]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)