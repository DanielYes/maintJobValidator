import os
import re
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from dotenv import load_dotenv

# Cargar configuración
load_dotenv()
SLACK_BOT_TOKEN = os.getenv("SLACK_TOKEN_BOT_EVI")
SLACK_APP_TOKEN = os.getenv("SLACK_TOKEN_APP_EVI")
MONITORED_CHANNEL_ID = os.getenv("MONITORED_CHANNEL_ID")

# Inicializar Slack
app = App(token=SLACK_BOT_TOKEN)

def extract_text(event):
    """Extrae todo el texto de un evento de mensaje incluyendo bloques y adjuntos."""
    text = event.get("text", "") or ""
    def _parse(blocks):
        extracted = ""
        if isinstance(blocks, list):
            for b in blocks: extracted += _parse(b)
        elif isinstance(blocks, dict):
            if "text" in blocks:
                if isinstance(blocks["text"], str): extracted += " " + blocks["text"]
                elif isinstance(blocks["text"], dict): extracted += " " + blocks["text"].get("text", "")
            if "elements" in blocks: extracted += _parse(blocks["elements"])
        return extracted

    if "blocks" in event: text += _parse(event["blocks"])
    if "attachments" in event:
        for att in event["attachments"]:
            for key in ["text", "pretext", "title"]:
                if key in att: text += " " + str(att[key])
            if "blocks" in att: text += _parse(att["blocks"])
    return text

@app.event("message")
def handle_message(body):
    event = body.get("event", {})
    channel = event.get("channel")
    
    if channel == MONITORED_CHANNEL_ID:
        message_text = extract_text(event)
        trigger = "Archivo ejecución de programación"
        
        if trigger.lower() in message_text.lower():
            # Extraer Datos con Regex (flexible para Slack markdown)
            fecha_match = re.search(r"Fecha[:\* \s]+([\d\-/]+)", message_text, re.IGNORECASE)
            turno_match = re.search(r"Turno[:\* \s]+(\w+)", message_text, re.IGNORECASE)
            
            val_fecha = fecha_match.group(1).strip() if fecha_match else "N/A"
            val_turno = turno_match.group(1).strip() if turno_match else "N/A"

            # Log Visual Profesional
            print("\n" + "🚀 " + "━"*36)
            print("  NUEVA EJECUCIÓN DETECTADA")
            print(f"  📅 Fecha: {val_fecha}")
            print(f"  🕒 Turno: {val_turno}")
            print("━"*40, flush=True)
        else:
            # Log minimalista para mensajes normales
            print("  ▫️ Mensaje recibido (sin disparador)", flush=True)

@app.event("app_mention")
def handle_mention(say):
    say("👋 ¡Hola! Soy **Bot Validador**. Estoy activo y monitoreando este canal.")

if __name__ == "__main__":
    print("\n" + "═"*45)
    print("🤖 Bot Validador: ESTADO ACTIVO")
    print(f"📡 Canal monitoreado: {MONITORED_CHANNEL_ID}")
    print("═"*45 + "\n", flush=True)
    
    SocketModeHandler(app, SLACK_APP_TOKEN).start()
