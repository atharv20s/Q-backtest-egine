# src/portfolio.py
from dataclasses import dataclass
from typing import List
from .utils import Signal, Order, Fill, SAFE_EPS

@dataclass
class Position:
    qty: float = 0.0

class Portfolio:
    """Turns target weights into orders, tracks cash/position/equity."""
    def __init__(self, symbol: str, init_cash: float = 100_000.0, max_leverage: float = 1.0):
        self.symbol = symbol
        self.cash = float(init_cash)
        self.pos = Position(0.0)
        self.max_leverage = float(max_leverage)
        self.equity_series = []   # list of (ts, equity)
        self.trade_count = 0
        self.traded_notional = 0.0

    def _equity_now(self, price: float) -> float:
        return self.cash + self.pos.qty * price

    def snapshot_equity(self, ts, price: float) -> None:
        """Record equity for analysis."""
        self.equity_series.append((ts, float(self._equity_now(price))))

    def on_signal(self, signal: Signal, price: float) -> List[Order]:
        """Convert target weight into actionable orders."""
        equity = self._equity_now(price)
        target_exposure = signal.target_weight * equity * self.max_leverage
        target_qty = target_exposure / max(price, SAFE_EPS)
        delta_qty = target_qty - self.pos.qty
        if abs(delta_qty) < 1e-8:
            return []
        side = 1 if delta_qty > 0 else -1
        return [Order(signal.ts, self.symbol, side=side, qty=abs(delta_qty))]

    def on_fill(self, fill: Fill) -> None:
        """Apply fill → update position, cash."""
        notional = fill.qty * fill.price
        self.trade_count += 1
        self.traded_notional += notional

        if fill.side > 0:  # Buy
            self.pos.qty += fill.qty
            self.cash -= notional + fill.fee
        else:              # Sell
            self.pos.qty -= fill.qty
            self.cash += notional - fill.fee
