from modules.response.telegram import Telegram


class Responder:
    def __init__(self):
        pass

    def react_to_threat(ip, malicious_score):
        if malicious_score > 0:
            message = f"Threat detected!\nIP: {ip}\nMalicious score: {malicious_score}"
            print(message)
            print("Simulated blocking")
            Telegram.send_telegram_alert(message)
        else:
            print(f"IP {ip} looks safe")
