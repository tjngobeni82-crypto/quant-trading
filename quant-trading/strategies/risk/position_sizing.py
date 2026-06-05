"""Risk management for SMC-based entries."""


class RiskManager:
    def __init__(self, equity: float, risk_per_trade_pct: float = 1.0):
        self.equity = equity
        self.risk_per_trade_pct = risk_per_trade_pct
        self.open_trades = 0

    def position_size(self, entry_price: float, stop_price: float) -> float:
        risk_per_unit = abs(entry_price - stop_price)
        if risk_per_unit == 0:
            return 0.0
        risk_amount = self.equity * (self.risk_per_trade_pct / 100.0)
        return risk_amount / risk_per_unit

    def can_open_trade(self, max_open_trades: int = 3) -> bool:
        return self.open_trades < max_open_trades
