from collections import deque
from .utils import Signal, Bar

class BaseStrategy:
    """Abstract base class: defines on_bar interface."""
    def on_bar(self, bar: Bar) -> Signal:
        raise NotImplementedError


class SMACrossover(BaseStrategy):
    """
    SMA (Simple Moving Average) Crossover Strategy
    - Goes long (w=1) when fast SMA > slow SMA
    - Flat (w=0) otherwise
    """

    def __init__(self, symbol: str, fast: int = 10, slow: int = 30):
        assert fast < slow, "fast must be less than slow"
        self.symbol = symbol
        self.fast = fast
        self.slow = slow

        # Rolling price windows (FIFO queues)
        self.window_fast = deque(maxlen=fast)
        self.window_slow = deque(maxlen=slow)
        self._last_weight = 0.0  # remember last decision

    def _sma(self, window: deque) -> float:
        """Helper: compute average of the window."""
        return sum(window) / len(window) if len(window) > 0 else float("nan")

    def on_bar(self, bar: Bar) -> Signal:
        """
        Called each new bar (price event).
        Returns Signal(timestamp, symbol, target_weight).
        """
        # Add new price to windows
        self.window_fast.append(bar.close)
        self.window_slow.append(bar.close)

        # Not enough history yet? keep last signal
        if len(self.window_slow) < self.slow:
            return Signal(bar.ts, self.symbol, target_weight=self._last_weight)

        # Compute moving averages
        sma_fast = self._sma(self.window_fast)
        sma_slow = self._sma(self.window_slow)

        # Generate signal: 1 if bullish, else 0
        target_weight = 1.0 if sma_fast > sma_slow else 0.0
        self._last_weight = target_weight

        return Signal(bar.ts, self.symbol, target_weight)
