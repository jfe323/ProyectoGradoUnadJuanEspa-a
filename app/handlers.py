# app/handlers.py
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ContextTypes

logger = logging.getLogger(__name__)

# Catálogo de planes (ejemplo)
PLANS = [
    {
        "id": "starter",
        "title": "Plan Starter",
        "price": "5 USD/mes",
        "desc": "Chatbot básico en Telegram. Respuestas predefinidas y soporte por correo."
    },
    {
        "id": "business",
        "title": "Plan Business",
        "price": "15 USD/mes",
        "desc": "Menús interactivos, mini-carrito y panel básico."
    },
    {
        "id": "pro",
        "title": "Plan Pro",
        "price": "30 USD/mes",
        "desc": "IA para respuestas, integración WhatsApp, panel avanzado."
    },
    {
        "id": "ultra",
        "title": "Plan Ultra",
        "price": "50 USD/mes",
        "desc": "Integraciones completas, personalización y soporte prioritario."
    }
]

# Helpers
def build_main_menu():
    keyboard = [
        [InlineKeyboardButton("📦 Ver planes", callback_data="menu_plans")],
        [InlineKeyboardButton("💬 Asesor IA", callback_data="menu_advisor")],
        [InlineKeyboardButton("🛠 Funcionalidades", callback_data="menu_features")],
        [InlineKeyboardButton("📱 Contacto", callback_data="menu_contact")],
        [InlineKeyboardButton("❓ FAQ", callback_data="menu_faq")]
    ]
    return InlineKeyboardMarkup(keyboard)

def build_plans_keyboard():
    keyboard = []
    for p in PLANS:
        keyboard.append([InlineKeyboardButton(f"{p['title']} — {p['price']}", callback_data=f"plan_{p['id']}")])
    keyboard.append([InlineKeyboardButton("↩️ Volver", callback_data="menu_back")])
    return InlineKeyboardMarkup(keyboard)

# Handlers
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = (f"Hola {user.first_name if user else ''} 👋\n\n"
            "Soy ChatPYMES — tu asistente para elegir y comprar chatbots para pequeñas empresas.\n\n"
            "Selecciona una opción del menú:")
    await update.message.reply_text(text, reply_markup=build_main_menu())

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Maneja todos los callback_data del menú inline."""
    query = update.callback_query
    await query.answer()  # evita el spinner
    data = query.data

    if data == "menu_plans":
        await query.edit_message_text("Estos son nuestros planes:", reply_markup=build_plans_keyboard())
        return

    if data.startswith("plan_"):
        plan_id = data.split("_", 1)[1]
        plan = next((p for p in PLANS if p["id"] == plan_id), None)
        if plan:
            text = f"*{plan['title']}* — {plan['price']}\n\n{plan['desc']}\n\nSi quieres, escribe 'contratar {plan['id']}' o pulsa ↩️ Volver."
            await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Volver", callback_data="menu_plans")]]), parse_mode="Markdown")
        else:
            await query.edit_message_text("Plan no encontrado.", reply_markup=build_main_menu())
        return

    if data == "menu_features":
        text = ("*Funcionalidades principales:*\n\n"
                "- Automatización de respuestas frecuentes\n"
                "- Menús y botones interactivos\n"
                "- Integración con WhatsApp (Pro+)\n"
                "- Panel administrativo para gestionar respuestas y usuarios\n\n"
                "¿Cuál te interesa más?")
        await query.edit_message_text(text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Volver", callback_data="menu_back")]]))
        return

    if data == "menu_contact":
        text = ("*Contacto*\n\n"
                "📧 Email: ventas@chatpymes.co\n"
                "📱 WhatsApp: +57 300 0000000\n"
                "🌐 Web: https://chatpymes.co\n\n"
                "También puedes escribir aquí tu pregunta y te responderemos.")
        await query.edit_message_text(text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Volver", callback_data="menu_back")]]))
        return

    if data == "menu_faq":
        text = ("*Preguntas frecuentes*\n\n"
                "Q: ¿Puedo pagar con Nequi?\nA: Sí, aceptamos Nequi y Daviplata.\n\n"
                "Q: ¿Cuánto tarda la implementación?\nA: Entre 24h y 72h según plan.\n\n"
                "Escribe tu pregunta si no está listada.")
        await query.edit_message_text(text, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Volver", callback_data="menu_back")]]))
        return

    if data == "menu_advisor":
        text = ("Soy tu asesor automático. Escribe tu consulta (ej. '¿Qué plan recomiendas para una ferretería?')\n\n"
                "Si quieres hablar con un asesor humano escribe 'asesor humano'.")
        # respond in place (edit) to keep chat clean
        await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("↩️ Volver", callback_data="menu_back")]]))
        return

    if data == "menu_back":
        # volver al menú principal
        await query.edit_message_text("Menú principal:", reply_markup=build_main_menu())
        return

    # default fallback
    await query.edit_message_text("Opción no reconocida. Volviendo al menú principal.", reply_markup=build_main_menu())

async def text_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejo básico de mensajes de texto libres (asesor IA simple + comandos de contratación)."""
    text = update.message.text.strip().lower()

    # comando de contratación simple: "contratar starter" o "contratar plan_id"
    if text.startswith("contratar"):
        parts = text.split()
        if len(parts) >= 2:
            plan_id = parts[1]
            plan = next((p for p in PLANS if p["id"] == plan_id), None)
            if plan:
                reply = (f"Perfecto. Has seleccionado *{plan['title']}*.\n\n"
                         "Un asesor se pondrá en contacto contigo para finalizar la compra.\n"
                         "También puedes pagar vía transferencia o acordar métodos locales.")
                await update.message.reply_text(reply, parse_mode="Markdown")
                # aquí podríamos notificar al admin con su chat id (si está configurado)
                return
        await update.message.reply_text("No reconocí el plan. Usa: contratar <starter|business|pro|ultra>")

    # peticiones comunes
    if "precio" in text or "costo" in text or "cuesta" in text:
        await update.message.reply_text("Nuestros planes empiezan desde *5 USD/mes*. Usa *📦 Ver planes* para ver los detalles.", parse_mode="Markdown")
        return

    if "asesor humano" in text or "hablar con un asesor" in text:
        await update.message.reply_text("He notificado a un asesor humano. Te contactarán en breve. (Demo: escribe 'contacto admin')") 
        return

    if text == "contacto admin":
        # demo de notificación al admin (si lo configuras)
        admin_id = context.bot_data.get("admin_id")
        if admin_id:
            await context.bot.send_message(admin_id, f"Usuario {update.effective_user.id} solicita contacto.")
            await update.message.reply_text("He enviado la solicitud al administrador.")
        else:
            await update.message.reply_text("Admin no configurado. En el proyecto real se notificaría al equipo de ventas.")
        return

    # fallback simple
    await update.message.reply_text("No entendí tu mensaje. Puedes usar el menú: /start")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = ("Comandos disponibles:\n"
            "/start - Abrir menú\n"
            "/planes - Ver planes\n"
            "/contacto - Información de contacto\n"
            "/faq - Preguntas frecuentes\n")
    await update.message.reply_text(text)
