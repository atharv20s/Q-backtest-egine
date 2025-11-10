# src/execution.py
from dataclasses import dataclass
from typing import List
from .utils import Order, Fill
import numpy as np

@dataclass
class FillResult:
    price: float
    fee: float

class SimulatedExecution:
    """
    Handles order execution with slippage, commission, and latency.
    """

    def __init__(self, slippage_bps=1.0, fee_abs=0.0, fee_pct=0.0002, latency=0.0):
        self.slippage_bps = slippage_bps
        self.fee_abs = fee_abs
        self.fee_pct = fee_pct
        self.latency = latency

    def fill(self, orders: List[Order], exec_price: float) -> List[Fill]:
        fills = []
        for o in orders:
            # Simulate random slippage in ±bps range
            slip = np.random.normal(0, self.slippage_bps / 1e4)
            price = exec_price * (1 + slip * o.side)
            fee = self.fee_abs + self.fee_pct * (price * o.qty)
            fills.append(Fill(ts=o.ts, symbol=o.symbol, side=o.side, qty=o.qty, price=price, fee=fee))
        return fills
