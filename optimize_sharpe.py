# optimize_sharpe.py

import os
import pandas as pd
from itertools import product
from src.data_handler import CSVDataHandler
from src.strategy import SMACrossover
from src.portfolio import Portfolio
from src.execution import SimulatedExecution
from src.performance import equity_to_metrics
from src.engine import BacktestEngine

# =====================
# CONFIG
# =====================
DATA = os.path.join("data", "toy_prices.csv")
SYMBOL = "ASSET"
INIT_CASH = 100_000.0

# search spaces
FAST_LIST = [5, 10, 15, 20]
SLOW_LIST = [30, 50, 75, 100]
LEV_LIST = [1.0, 1.2]
SLIPPAGE_LIST = [1.0, 0.5]
FEE_LIST = [0.0002, 0.0001]

# results table
results = []

data = CSVDataHandler(DATA, symbol=SYMBOL)

# =====================
# LOOP
# =====================
for fast, slow, lev, slp, fee in product(FAST_LIST, SLOW_LIST, LEV_LIST, SLIPPAGE_LIST, FEE_LIST):
    if fast >= slow:
        continue

    strat = SMACrossover(symbol=SYMBOL, fast=fast, slow=slow)
    port = Portfolio(symbol=SYMBOL, init_cash=INIT_CASH, max_leverage=lev)
    execu = SimulatedExecution(slippage_bps=slp, fee_pct=fee)
    engine = BacktestEngine(data, strat, port, execu, None)
    eq = engine.run()
    m = equity_to_metrics(eq)

    if m["max_drawdown"] <= 0.10:  # safe risk limit
        results.append({
            "fast": fast,
            "slow": slow,
            "lev": lev,
            "slippage_bps": slp,
            "fee_pct": fee,
            "sharpe": m["sharpe"],
            "calmar": m["calmar"],
            "mdd": m["max_drawdown"],
            "ann_vol": m["ann_vol"],
            "ann_return": m["ann_return"]
        })

df = pd.DataFrame(results)
df_sorted = df.sort_values("sharpe", ascending=False).reset_index(drop=True)

print("Top 10 optimized strategies (Sharpe vs safety):")
print(df_sorted.head(10))

# save results
os.makedirs("output", exist_ok=True)
df_sorted.to_csv("output/optimized_sharpe.csv", index=False)
print("\n✅ Saved: output/optimized_sharpe.csv")

import matplotlib.pyplot as plt

plt.figure(figsize=(8, 6))
plt.scatter(df_sorted["mdd"] * 100, df_sorted["sharpe"], c=df_sorted["ann_return"], cmap="viridis", s=60)
plt.colorbar(label="Annualized Return (%)")
plt.xlabel("Max Drawdown (%)")
plt.ylabel("Sharpe Ratio")
plt.title("Sharpe vs Drawdown Frontier")
plt.grid(True)
plt.tight_layout()
plt.savefig("output/sharpe_frontier.png", dpi=200)
plt.show()
