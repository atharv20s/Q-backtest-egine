import os
from src.data_handler import CSVDataHandler
from src.strategy import SMACrossover
from src.portfolio import Portfolio
from src.execution import SimulatedExecution
from src.performance import equity_to_metrics
from src.engine import BacktestEngine
from src.report import Reporter
from src import performance

try:
    from src.llm_agent import summarize_results
except Exception:
    summarize_results = None

DATA = os.path.join("data", "toy_prices.csv")
SYMBOL = "ASSET"

FAST, SLOW = 10, 30
INIT_CASH = 100_000.0
SLIPPAGE_BPS = 1.0
FEE_ABS = 0.0
FEE_PCT = 0.0002

def main():
    data = CSVDataHandler(DATA, symbol=SYMBOL)
    strat = SMACrossover(symbol=SYMBOL, fast=FAST, slow=SLOW)
    port = Portfolio(symbol=SYMBOL, init_cash=INIT_CASH)
    execu = SimulatedExecution(slippage_bps=SLIPPAGE_BPS, fee_abs=FEE_ABS, fee_pct=FEE_PCT)

    engine = BacktestEngine(data, strat, port, execu, performance)
    equity_df = engine.run()

    metrics = equity_to_metrics(equity_df)
    print("Metrics:", metrics)

    rep = Reporter(out_dir="output")
    eq_path = rep.save_equity_plot(equity_df)
    m_path = rep.save_metrics_json(metrics)

    if summarize_results:
        text = summarize_results(metrics)
        rep.save_text(text, "summary.txt")
        print("\nAuto Summary (first lines):\n", "\n".join(text.splitlines()[:8]))

    print("\nSaved:\n-", eq_path, "\n-", m_path, ("\n- output/summary.txt" if summarize_results else ""))

if __name__ == "__main__":
    main()
