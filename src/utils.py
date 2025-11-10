from __future__ import annotations
from dataclasses import dataclass
from typing import Optional

# Small safety constant
SAFE_EPS = 1e-12  # to avoid division by zero in math

@dataclass
class Bar:
    ts: "pd.Timestamp"  # timestamp
    open: float
    high: float
    low: float
    close: float
    volume: float
    # Represents one OHLCV market bar (price snapshot)

@dataclass
class Order:
    ts: "pd.Timestamp"
    symbol: str
    side: int  # +1 buy, -1 sell
    qty: float
    # Represents intent to trade certain quantity

@dataclass
class Fill:
    ts: "pd.Timestamp"
    symbol: str
    side: int
    qty: float
    price: float
    fee: float
    # Represents the executed trade (after slippage and fees)

@dataclass
class Signal:
    ts: "pd.Timestamp"
    symbol: str
    target_weight: float  # fraction of equity: -1..+1
    # Represents the strategy's target exposure each time
