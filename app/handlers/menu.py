# app/handlers/menu.py
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto
from telegram.ext import ContextTypes

from app.keyboards.main_menu import main_menu_keyboard
from app.keyboards.catalog_menu import catalog_inline_keyboard
from app.services.products import get_products
from app.services.intents import detect_intent
from app.services.ai_service import ask_ai


async def handle_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    # Detección inteligente de intención
    intent = detect_intent(text)
    if intent:
        text = intent

    # MENÚ PRINCIPAL
    if text == "Ver chatbots disponibles":
        await update.message.reply_text(
            "Catálogo 2025 – Elige el chatbot que cambiará tu negocio:",
            reply_markup=catalog_inline_keyboard()
        )
        return

    if text == "¿Qué chatbot necesito?":
        await update.message.reply_text(
            "Cuéntame en una frase qué quieres lograr (vender más, atender 24/7, WhatsApp oficial, etc.) y te digo cuál es perfecto para ti",
            reply_markup=main_menu_keyboard()
        )
        return

    if text == "Contacto":
        await update.message.reply_text(
            "Contáctanos YA:\n\nWhatsApp: +57 320 000 0000\nEmail: hola@chatbotpymes.com\nTe respondemos en minutos",
            reply_markup=main_menu_keyboard()
        )
        return

    if text == "Preguntas frecuentes":
        await update.message.reply_text(
            "Preguntas más comunes:\n\n"
            "• Entrega: 3 a 7 días hábiles\n"
            "• Garantía: 30 días (dinero devuelto)\n"
            "• Soporte: Vitalicio por WhatsApp\n"
            "• Pagos: Tarjeta, Nequi, PSE, efectivo\n"
            "• Personalización 100% incluida",
            reply_markup=main_menu_keyboard()
        )
        return

    # IA REAL AL RESCATE (responde cualquier cosa)
    await update.message.reply_chat_action("typing")
    respuesta = await ask_ai(f"El usuario dijo: '{text}'. Responde como experto vendedor de chatbots en español colombiano, cercano y profesional.")
    await update.message.reply_text(respuesta + "\n\n¿En qué más te ayudo?", reply_markup=main_menu_keyboard())


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    products = get_products()

    if query.data == "back_main":
        await query.edit_message_text("Menú principal", reply_markup=main_menu_keyboard())
        return

    if query.data == "show_catalog":
        await query.edit_message_caption(
            caption="Catálogo 2025 – Elige tu futuro:",
            parse_mode="Markdown",
            reply_markup=catalog_inline_keyboard()
        )
        return

    # Mostrar producto (todos los 5)
    prod = next((p for p in products if p["id"] == query.data.replace("prod_", "")), None)
    if prod:
        features = "\n".join([f"• {f}" for f in prod["features"]])
        keyboard = InlineKeyboardMarkup([
            [InlineKeyboardButton("LO QUIERO YA",
                url=f"https://wa.me/573200000000?text=¡Hola!%20Quiero%20el%20{prod['name']}%20por%20${prod['price']}%20USD!")],
            [InlineKeyboardButton("Volver al catálogo", callback_data="show_catalog")]
        ])

        caption = f"*{prod['name']}*\n\n{prod['desc']}\n\n*Precio: ${prod['price']} USD/mes*\n\n*Incluye:*\n{features}"

        await query.edit_message_media(
            media=InputMediaPhoto(prod["img"], caption=caption, parse_mode="Markdown"),
            reply_markup=keyboard
        )