# app/services/ai_service.py
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Verificamos que la clave exista
api_key = os.getenv("GROQ_API_KEY")
if api_key is None or not api_key.strip():
    print("ERROR: GROQ_API_KEY no encontrada en .env")
    client = None
else:
    client = Groq(api_key=api_key.strip())

async def ask_ai(question: str) -> str:
    if client is None:
        return "La IA está en mantenimiento, pero te ayudo igual. ¿Cuál plan te interesa?"

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Eres el mejor vendedor de chatbots para PYMES en Colombia. Hablas español natural, cercano y profesional. Conoces los 5 planes: Básico ($79), Ventas ($149), WhatsApp ($199), Premium ($349) y Ultra IA 2025 ($599)."},
                {"role": "user", "content": question}
            ],
            temperature=0.7,
            max_tokens=600,
            timeout=20
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"Error Groq: {e}")  # Esto te ayuda a depurar
        return "¡Ups! La IA tuvo un pequeño tropiezo, pero sigo aquí para ayudarte. ¿Me repites la pregunta o prefieres ver el catálogo?"