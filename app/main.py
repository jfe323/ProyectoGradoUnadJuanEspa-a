# app/main.py
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from app.config import BOT_TOKEN
from app.handlers.start import start
from app.handlers.menu import handle_menu, button

def main():
    app = Application.builder().token(BOT_TOKEN).build()

    # Handlers en orden correcto
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))           # Primero los botones
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_menu))

    print("Chatbot Ultra IA 2025 activado – Vendiendo 24/7")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()