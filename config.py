import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_sdk import WebClient

# Load environment variables
load_dotenv()

# Slack Tokens
token_app = os.getenv("SLACK_TOKEN_APP_EVI")
token_bot = os.getenv("SLACK_TOKEN_BOT_EVI")

# Initialize App and Client
app = App(token=token_bot)
client_slack = WebClient(token=token_bot)

# Configuration variables
model_llm = "gpt-4"  # Default placeholder
