# app/services/products.py
def get_products():
    return [
        {
            "id": "basic",
            "name": "Chatbot Básico",
            "price": 79,
            "desc": "Perfecto para empezar. Responde FAQs 24/7 en web y redes sociales. Ideal para negocios pequeños que quieren automatizar lo básico.",
            "features": ["Respuestas automáticas", "Web + Facebook", "Hasta 500 mensajes/mes", "Plantillas listas", "Soporte por email"],
            "img": "https://i.imgur.com/2ZcP9Qk.png"
        },
        {
            "id": "sales",
            "name": "Chatbot de Ventas",
            "price": 149,
            "desc": "Convierte visitas en clientes. Captura leads, recomienda productos y cierra ventas automáticamente. Perfecto para e-commerce.",
            "features": ["Carrito integrado", "Upsell automático", "Pagos directos", "Leads a WhatsApp", "Analítica de ventas"],
            "img": "https://i.imgur.com/X7kL9pM.png"
        },
        {
            "id": "whatsapp",
            "name": "Chatbot WhatsApp Business",
            "price": 199,
            "desc": "Número oficial verificado. Mensajes masivos, catálogos y atención 24/7 por WhatsApp. El más vendido en Colombia.",
            "features": ["Tick verde oficial", "Mensajes masivos", "Catálogo interactivo", "CRM integrado", "Notificaciones automáticas"],
            "img": "https://i.imgur.com/8Jm4vNc.png"
        },
        {
            "id": "premium",
            "name": "Chatbot Premium con IA",
            "price": 349,
            "desc": "Inteligencia artificial real. Usa GPT-4 y Grok. Habla como humano, aprende solo y personaliza cada conversación.",
            "features": ["GPT-4 + Grok", "Memoria de clientes", "Multilingüe", "Entrenamiento con documentos", "Soporte prioritario"],
            "img": "https://i.imgur.com/Y5pL2vX.png"
        },
        {
            "id": "ultra",
            "name": "Chatbot Ultra IA 2025",
            "price": 599,
            "desc": "El chatbot más avanzado del mundo. Combina Grok, GPT-4o y Claude 3.5. Genera imágenes, recuerda todo, vende solo y nunca duerme.",
            "features": [
                "Multi-IA: Grok + GPT-4o + Claude 3.5",
                "Memoria infinita",
                "Genera imágenes y código en vivo",
                "Análisis emocional",
                "Entrenamiento automático",
                "100+ idiomas perfectos",
                "Integración total con todo",
                "Soporte humano + IA 24/7"
            ],
            "img": "https://i.imgur.com/fB9kR2m.png"
        }
    ]