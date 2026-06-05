"""Backtest runner for momentum strategy."""
from typing import Optional

import pandas as pd

from strategies.momentum.signal import generate_signals, MomentumConfig


def run_backtest(df: pd.DataFrame, config: Optional[MomentumConfig] = None, initial_equity: float = 100_000.0):
    df = generate_signals(df, config)
    position = 0
    entry_price = 0.0
    equity = initial_equity
    trades = []

    for i in range(len(df)):
        row = df.iloc[i]

        # Enter long
        if position == 0 and bool(row["entry_long"]):
            position = 1
            entry_price = float(row["close"])

        # Enter short
        elif position == 0 and bool(row["entry_short"]):
            position = -1
            entry_price = float(row["close"])

        # Exit long -> short
        elif position == 1 and bool(row["entry_short"]):
            pnl = (row["close"] - entry_price) / entry_price * equity
            equity += pnl
            trades.append({"side": "long", "entry": entry_price, "exit": float(row["close"]), "pnl": float(pnl)})
            position = -1
            entry_price = float(row["close"])

        # Exit short -> long
        elif position == -1 and bool(row["entry_long"]):
            pnl = (entry_price - row["close"]) / entry_price * equity
            equity += pnl
            trades.append({"side": "short", "entry": entry_price, "exit": float(row["close"]), "pnl": float(pnl)})
            position = 1
            entry_price = float(row["close"])

    if position != 0:
        last_close = float(df["close"].iloc[-1])
        side = "long" if position == 1 else "short"
        pnl = (last_close - entry_price) / entry_price * equity if side == "long" else (entry_price - last_close) / entry_price * equity
        equity += pnl
        trades.append({"side": side, "entry": entry_price, "exit": last_close, "pnl": float(pnl)})

    results = pd.DataFrame(trades)
    summary = {
        "final_equity": round(float(equity), 2),
        "trade_count": int(len(results)),
        "win_rate": float((results["pnl"] > 0).mean()) if len(results) else 0.0,
        "total_pnl": float(results["pnl"].sum()) if len(results) else 0.0,
        "max_drawdown": 0.0,
    }
    return results, summary
