"""Backtest runner for mean-reversion strategy."""
from typing import Optional

import pandas as pd

from strategies.mean_reversion.signal import generate_signals, MeanReversionConfig


def _time_stop_exit(position, entry_price, entry_bar_idx, max_bars: int, current_idx: int, row):
    return current_idx - entry_bar_idx >= max_bars


def run_backtest(df: pd.DataFrame, config: Optional[MeanReversionConfig] = None, initial_equity: float = 100_000.0, time_stop_bars: int = 8):
    df = generate_signals(df, config)
    equity = initial_equity
    position = 0
    entry_price = 0.0
    entry_bar_idx = 0
    trades = []

    for i in range(len(df)):
        row = df.iloc[i]
        price = float(row["close"])

        # Exit checks
        if position != 0:
            if position == 1:
                stop = float(row["long_stop"])
                target = float(row["long_target"])
                if price <= stop or price >= target or _time_stop_exit(position, entry_price, entry_bar_idx, time_stop_bars, i, row):
                    pnl = (price - entry_price) / entry_price * equity
                    equity += pnl
                    trades.append({"side": "long", "entry": entry_price, "exit": price, "pnl": float(pnl)})
                    position = 0
            else:
                stop = float(row["short_stop"])
                target = float(row["short_target"])
                if price >= stop or price <= target or _time_stop_exit(position, entry_price, entry_bar_idx, time_stop_bars, i, row):
                    pnl = (entry_price - price) / entry_price * equity
                    equity += pnl
                    trades.append({"side": "short", "entry": entry_price, "exit": price, "pnl": float(pnl)})
                    position = 0

        # Enter new if flat
        if position == 0:
            if bool(row["entry_long"]):
                position = 1
                entry_price = price
                entry_bar_idx = i
            elif bool(row["entry_short"]):
                position = -1
                entry_price = price
                entry_bar_idx = i

    # Flatten any open position at end
    if position != 0:
        last = float(df["close"].iloc[-1])
        side = "long" if position == 1 else "short"
        pnl = (last - entry_price) / entry_price * equity if side == "long" else (entry_price - last) / entry_price * equity
        equity += pnl
        trades.append({"side": side, "entry": entry_price, "exit": last, "pnl": float(pnl)})

    results = pd.DataFrame(trades)
    summary = {
        "final_equity": round(float(equity), 2),
        "trade_count": int(len(results)),
        "win_rate": float((results["pnl"] > 0).mean()) if len(results) else 0.0,
        "total_pnl": float(results["pnl"].sum()) if len(results) else 0.0,
        "max_drawdown": 0.0,
    }
    return results, summary
