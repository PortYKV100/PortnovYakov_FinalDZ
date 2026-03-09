import json
import pandas as pd


class JSONCollector:
    def __init__(self):
        pass

    def load_suricata_logs(path):
        logs = []

        with open(path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                logs.append(json.loads(line))
        return pd.DataFrame(logs)
