class Analyzer:
    def __init__(self):
        pass

    def find_suspicious_ips(df, threshold=5):
        ip_counts = df.groupby("src_ip").size().reset_index(name="count")
        suspicious = ip_counts[ip_counts["count"] >= threshold]
        return suspicious
