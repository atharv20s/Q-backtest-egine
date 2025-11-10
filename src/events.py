# src/events.py

class MarketEvent:
    def __init__(self, symbol, timestamp, price):
        self.type = "MARKET"
        self.symbol = symbol
        self.timestamp = timestamp
        self.price = float(price)   # <-- Force numeric type


class SignalEvent:
    def __init__(self, symbol, signal_type, timestamp):
        self.type = "SIGNAL"
        self.symbol = symbol
        self.signal_type = signal_type
        self.timestamp = timestamp


class OrderEvent:
    def __init__(self, symbol, order_type, timestamp):
        self.type = "ORDER"
        self.symbol = symbol
        self.order_type = order_type
        self.timestamp = timestamp


class FillEvent:
    def __init__(self, symbol, fill_price, timestamp, quantity=1):
        self.type = "FILL"
        self.symbol = symbol
        self.fill_price = float(fill_price)
        self.timestamp = timestamp
        self.quantity = quantity
