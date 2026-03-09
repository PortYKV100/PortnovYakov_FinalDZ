import requests
from modules.config.config import Config


class Telegram:
    def __init__(self):
        pass

    def send_telegram_alert(message):
        url = f"https://api.telegram.org/bot{Config.TELEGRAM_TOKEN}/sendMessage"
        payload = {
            "chat_id": Config.TELEGRAM_CHAT_ID,
            "text": message
        }
        requests.post(url, data=payload)
