import pandas as pd

class BacktestEngine:
    def __init__(self, data_handler, strategy, portfolio, execution, performance_mod):
        self.data = data_handler
        self.strategy = strategy
        self.portfolio = portfolio
        self.execution = execution
        self.perf_mod = performance_mod

    def run(self) -> pd.DataFrame:
        for bar in self.data.bars():
            signal = self.strategy.on_bar(bar)
            orders = self.portfolio.on_signal(signal, price=bar.close)
            fills = self.execution.fill(orders, exec_price=bar.close)
            for f in fills:
                self.portfolio.on_fill(f)
            self.portfolio.snapshot_equity(bar.ts, price=bar.close)
        eq = pd.DataFrame(self.portfolio.equity_series, columns=["timestamp", "equity"]).set_index("timestamp")
        return eq
