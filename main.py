import argparse

from modules.collector.json_collector import JSONCollector
from modules.collector.api_collector import APIColelctor
from modules.analysis.analyzer import Analyzer
from modules.response.responder import Responder
from modules.analysis.report import Report


def run_ip_check(ip):
    print(f"Checking IP: {ip}")
    score = APIColelctor.check_ip(ip)
    if score is None:
        print("Error contacting VirusTotal")
        return
    Responder.react_to_threat(ip, score)


def run_log_analysis(path):
    print(f"Analyzing logs: {path}")
    df = JSONCollector.load_suricata_logs(path)
    suspicious = Analyzer.find_suspicious_ips(df)
    if suspicious.empty:
        print("No suspicious IPs found")
        return
    print("\nSuspicious IPs:")
    print(suspicious)
    for ip in suspicious["src_ip"]:
        score = APIColelctor.check_ip(ip)
        if score is not None:
            Responder.react_to_threat(ip, score)
    Report.save_report(df)
    Report.save_graph(df)


def main():
    parser = argparse.ArgumentParser(description="Simple threat analyzer")
    parser.add_argument(
        "--logs",
        help="Path to Suricata logs JSON file"
    )
    parser.add_argument(
        "--ip",
        help="Check single IP using VirusTotal"
    )
    args = parser.parse_args()
    if args.ip:
        run_ip_check(args.ip)
    elif args.logs:
        run_log_analysis(args.logs)
    else:
        print("Specify --ip or --logs")


if __name__ == "__main__":
    main()
