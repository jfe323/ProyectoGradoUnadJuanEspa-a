# app/services/intents.py
def detect_intent(text: str) -> str | None:
    text = text.lower().strip()

    # Palabras clave por intención
    catalog_keywords = ["ver", "catalogo", "catálogo", "chatbots", "disponibles", "planes", "opciones", "precios", "cuanto cuesta", "cuánto cuesta", "precio"]
    recommendation_keywords = ["que necesito", "qué necesito", "recomiendame", "recomiéndame", "ayuda", "cuál me sirve", "no sé cuál", "cuál es mejor"]
    contact_keywords = ["contacto", "hablar", "whatsapp", "teléfono", "número", "hablar con alguien", "persona", "humano"]
    faq_keywords = ["pregunta", "duda", "faq", "frecuentes", "garantía", "tiempo", "entrega", "pago"]

    if any(word in text for word in catalog_keywords):
        return "Ver chatbots disponibles"
    if any(word in text for word in recommendation_keywords):
        return "¿Qué chatbot necesito?"
    if any(word in text for word in contact_keywords):
        return "Contacto"
    if any(word in text for word in faq_keywords):
        return "Preguntas frecuentes"

    return None  # No entendió → vuelve al menú normal