from flask import Flask, request
import requests
import os

app = Flask(__name__)

TOKEN = os.environ.get("TOKEN")
BASE_URL = "https://tapi.bale.ai/bot"


def send_message(chat_id, text):
    requests.post(
        f"{BASE_URL}/sendMessage",
        headers={"Authorization": f"Bearer {TOKEN}"},
        json={"chat_id": chat_id, "text": text}
    )


@app.route("/")
def home():
    return "Bot is alive"


@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    if "message" in data:
        chat_id = data["message"]["chat"]["id"]
        text = data["message"]["text"]

        send_message(chat_id, f"دریافت شد: {text}")

    return "OK"


if __name__ == "__main__":
    app.run()