import requests
from modules.config.config import Config


class APIColelctor:
    def __init__(self):
        pass

    def check_ip(ip):
        url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip}"
        headers = {
            "x-apikey": Config.VIRUS_TOTAL_API_Key
        }
        response = requests.get(url, headers=headers)
        if response.status_code != 200:
            return None
        data = response.json()
        stats = data["data"]["attributes"]["last_analysis_stats"]
        return stats["malicious"]
