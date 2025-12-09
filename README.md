# 🤖 Proyecto de Grado: Chatbot para Pymes

## 🎓 Autor
Juan Fernando España (jfe323)

## 🌟 Descripción del Proyecto
Este repositorio contiene el código fuente para el **Chatbot de Gestión y Ventas para Pymes**, desarrollado utilizando la API de **Telegram** con la librería `python-telegram-bot`. El objetivo es ofrecer a las pequeñas y medianas empresas una herramienta automatizada para responder preguntas frecuentes, mostrar un catálogo de productos/servicios y gestionar solicitudes iniciales de clientes.

---

## ⚙️ Requisitos del Sistema

Para ejecutar este proyecto, necesitas tener instalado lo siguiente:

* **Python 3.10+**
* **Git**

---

## 🚀 Instalación y Ejecución

Sigue estos pasos para poner en marcha el chatbot:

### 1. Clonar el Repositorio

Abre tu terminal y descarga el proyecto:

```bash
git clone [https://github.com/jfe323/ProyectoGradoUnadJuanEspa-a.git](https://github.com/jfe323/ProyectoGradoUnadJuanEspa-a.git)
cd ProyectoGradoUnadJuanEspa-a
2. Configurar el Entorno Virtual

python -m venv venv
# En Windows (CMD/PowerShell)
.\venv\Scripts\activate
# En Linux/macOS o Git Bash
source venv/bin/activate

3. Instalar DependenciasInstala todas las librerías necesarias especificadas en requirements.txt:Bashpip install -r requirements.txt
4. Configurar Variables de EntornoEl proyecto requiere el token de tu bot de Telegram.Crea un archivo llamado .env en la raíz del proyecto.Agrega tu token de la siguiente manera:TELEGRAM_TOKEN="TU_TOKEN_AQUI_OBTENIDO_DE_BOTFATHER"
5. Ejecutar el ChatbotUna vez configurado, ejecuta el archivo principal:Bashpython app/main.py
📚 Estructura del CódigoEl código está organizado modularmente en la carpeta app/:Carpeta/ArchivoPropósitoapp/main.pyPunto de entrada principal para iniciar el bot.app/handlers/Contiene funciones que responden a comandos (como /start) y mensajes del usuario.app/keyboards/Contiene funciones para crear teclados personalizados (como catalog_menu_keyboard).requirements.txtLista de dependencias de Python..gitignoreConfigura Git para ignorar venv/ y .env.
