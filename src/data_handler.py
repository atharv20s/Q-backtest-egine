import pandas as pd
from typing import Iterator
from .utils import Bar

class CSVDataHandler:
    """
    Reads OHLCV data from a CSV file and yields one Bar at a time.
    Think of it as the 'market data feed' in your backtest.
    """

    def __init__(self, csv_path: str, symbol: str = "ASSET"):
        self.symbol = symbol
        df = pd.read_csv(csv_path)

        # Ensure timestamp exists and is in datetime format
        if "timestamp" not in df.columns:
            raise ValueError("CSV must contain a 'timestamp' column")
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df.set_index("timestamp", inplace=True)

        # Verify columns exist
        required = {"open", "high", "low", "close", "volume"}
        if not required.issubset(df.columns):
            raise ValueError(f"CSV must contain columns: {sorted(required)}")

        self.df = df

    def __len__(self):
        return len(self.df)

    def bars(self) -> Iterator[Bar]:
        """
        Generator that yields each row of data as a Bar object.
        Each 'bar' = one time-step (t).
        """
        for ts, row in self.df.iterrows():
            yield Bar(
                ts=ts,
                open=float(row.open),
                high=float(row.high),
                low=float(row.low),
                close=float(row.close),
                volume=float(row.volume),
            )
