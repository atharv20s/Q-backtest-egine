# make_toy_prices.py — generates a simple CSV file for testing
import os
import numpy as np
import pandas as pd

# Set a seed for reproducibility
import time
np.random.seed(int(time.time()))


# Simulation parameters
N = 400               # number of trading days
mu = 0.0004           # average daily return (~0.04%)
sigma = 0.01          # daily volatility (~1%)

# Step 1: Generate returns r_t ~ Normal(mu, sigma)
returns = np.random.normal(mu, sigma, N)

# Step 2: Convert returns to prices
prices = [100.0]  # start price
for r in returns[1:]:
    prices.append(prices[-1] * (1 + r))

# Step 3: Build OHLCV (Open, High, Low, Close, Volume)
idx = pd.date_range("2022-01-01", periods=N, freq="B", tz="UTC")
close = np.array(prices)
openp = close * (1 + np.random.normal(0, 0.0005, N))
high = np.maximum(openp, close) * (1 + np.abs(np.random.normal(0, 0.001, N)))
low = np.minimum(openp, close) * (1 - np.abs(np.random.normal(0, 0.001, N)))
volume = np.random.randint(10_000, 50_000, N)

# Step 4: Make DataFrame
df = pd.DataFrame({
    "timestamp": idx,
    "open": openp,
    "high": high,
    "low": low,
    "close": close,
    "volume": volume
})

# Step 5: Save CSV
os.makedirs("data", exist_ok=True)
df.to_csv("data/toy_prices.csv", index=False)

print(f"✅ Wrote data/toy_prices.csv with {len(df)} rows")
