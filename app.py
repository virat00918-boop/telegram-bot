from flask import Flask, request
import requests
import os

TOKEN = os.getenv("BOT_TOKEN")
API_URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    chat_id = data["message"]["chat"]["id"]
    text = data["message"].get("text", "")

    reply = f"Hello 👋 You said: {text}"

    requests.post(f"{API_URL}/sendMessage", json={
        "chat_id": chat_id,
        "text": reply
    })

    return "ok"
