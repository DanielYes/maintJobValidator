import os
import threading
from slack_bolt.adapter.socket_mode import SocketModeHandler
from config import app, client_slack, token_app

# --- Configuration ---
# Channel to monitor
MONITORED_CHANNEL_ID = "C0A4TU13JET"

# --- Helper Functions ---
def get_channel_name(channel_id):
    try:
        if channel_id.startswith('D'):
            return "DM"
        response = client_slack.conversations_info(channel=channel_id)
        return response["channel"]["name"]
    except Exception:
        return "Unknown"

def get_user_name(user_id):
    try:
        response = client_slack.users_info(user=user_id)
        return response["user"]["real_name"]
    except Exception:
        return "Unknown"

# --- Event Handlers ---
@app.event("message")
def handle_message_events(body, client):
    event = body.get("event", {})
    channel_id = event.get("channel")
    user_id = event.get("user")
    text = event.get("text", "")
    
    # Detect if it's a workflow message (usually no user_id or specific subtype)
    is_workflow = not user_id and (event.get("app_id") or event.get("subtype") in ["bot_message", "workflow_builder"])

    # Monitor specific channel
    if channel_id == MONITORED_CHANNEL_ID:
        # Get user or workflow name
        user_name = "Workflow Builder" if is_workflow else get_user_name(user_id)
        
        # Log basic info
        print(f"\n📩 Message received in {channel_id} from {user_name}")

        # Logic to capture the specific "Archivo ejecución de programación" message
        message_text = text or ""
        
        # Extract text from blocks (common in workflows)
        if "blocks" in event:
            for block in event["blocks"]:
                if "text" in block and "text" in block["text"]:
                    message_text += " " + block["text"]["text"]
                if "elements" in block:
                    for element in block["elements"]:
                        if "elements" in element:
                            for sub in element["elements"]:
                                if "text" in sub:
                                    message_text += " " + sub["text"]

        # Trigger detection based on image: "Archivo ejecución de programación"
        if "Archivo ejecución de programación" in message_text:
            print("🎯 Target workflow message detected!")
            
            # TODO: Add logic to extract Fecha, Turno and File
            # Example parsing (simplified):
            # fecha = extract_field(message_text, "Fecha:")
            # turno = extract_field(message_text, "Turno:")
            
            # Start your process here
            # trigger_validation_process(event)

# --- Main ---
if __name__ == "__main__":
    print(f"⚡️ Bot is running and monitoring channel {MONITORED_CHANNEL_ID}...", flush=True)
    SocketModeHandler(app, token_app).start()
