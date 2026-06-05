"""
SMC Order Block Detector (starter logic)
Identifies bullish/bearish order blocks from OHLCV data.
"""

import pandas as pd


def detect_order_blocks(df: pd.DataFrame, lookback: int = 20) -> pd.DataFrame:
    """
    Returns DataFrame with order block markers.
    Expected columns: open, high, low, close, volume
    """
    df = df.copy()
    bullish_ob = [False] * len(df)
    bearish_ob = [False] * len(df)

    for i in range(lookback, len(df)):
        window = df.iloc[i - lookback : i]
        last_close = window["close"].iloc[-1]
        last_low = window["low"].iloc[-1]
        last_high = window["high"].iloc[-1]

        max_high = window["high"].max()
        min_low = window["low"].min()

        # Simple placeholders — refine with FVG/Breaker Block logic later
        if last_close > max_high and last_close > last_low:
            bullish_ob[i] = True
        if last_close < min_low and last_close < last_high:
            bearish_ob[i] = True

    df["bullish_ob"] = bullish_ob
    df["bearish_ob"] = bearish_ob
    return df
