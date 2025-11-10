import json, os
import matplotlib.pyplot as plt

class Reporter:
    def __init__(self, out_dir: str = "output"):
        self.out_dir = out_dir
        os.makedirs(out_dir, exist_ok=True)

    def save_equity_plot(self, equity_df, fname: str = "equity.png"):
        ax = equity_df["equity"].plot(title="Equity Curve")
        fig = ax.get_figure()
        fig.tight_layout()
        path = f"{self.out_dir}/{fname}"
        fig.savefig(path, dpi=150)
        plt.close(fig)
        return path

    def save_metrics_json(self, metrics: dict, fname: str = "metrics.json"):
        path = f"{self.out_dir}/{fname}"
        with open(path, "w") as f:
            json.dump(metrics, f, indent=2)
        return path

    def save_text(self, text: str, fname: str = "summary.txt"):
        path = f"{self.out_dir}/{fname}"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
