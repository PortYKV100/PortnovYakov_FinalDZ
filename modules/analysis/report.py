import matplotlib.pyplot as plt


class Report:
    @staticmethod
    def save_report(df):
        df.to_csv("report.csv", index=False)

    @staticmethod
    def save_graph(df):
        counts = df.groupby("src_ip").size()
        counts.sort_values(ascending=False).head(5).plot(kind="bar")
        plt.title("Топ 5 IP адрессов по активности")
        plt.xlabel("IP")
        plt.ylabel("Событие")
        plt.tight_layout()
        plt.savefig("top_ips.png")
