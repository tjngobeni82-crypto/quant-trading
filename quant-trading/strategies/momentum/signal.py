"""Momentum strategy with configurable filters."""
from dataclasses import dataclass
from typing import Optional, Tuple

import pandas as pd

from strategies.momentum.indicators import rsi, macd, momentum, atr


@dataclass
class MomentumConfig:
    momentum_length: int = 10
    rsi_length: int = 14
    rsi_long_min: float = 45.0
    rsi_short_max: float = 55.0
    macd_fast: int = 12
    macd_slow: int = 26
    macd_signal: int = 9
    atr_length: int = 14


def generate_signals(df: pd.DataFrame, config: Optional[MomentumConfig] = None) -> pd.DataFrame:
    if config is None:
        config = MomentumConfig()

    df = df.copy()
    close = df["close"]

    df["momentum"] = momentum(close, config.momentum_length)
    df["rsi"] = rsi(close, config.rsi_length)
    df["macd"], df["macd_signal"], df["macd_hist"] = macd(
        close, config.macd_fast, config.macd_slow, config.macd_signal
    )
    df["atr"] = atr(df, config.atr_length)

    # Base direction
    df["signal_base"] = 0
    df.loc[df["momentum"] > 0, "signal_base"] = 1
    df.loc[df["momentum"] < 0, "signal_base"] = -1

    # Long filter: trend up + RSI not extended down
    long_mask = (df["signal_base"] == 1) & (df["rsi"] > config.rsi_long_min)
    # Short filter: trend down + RSI not extended up
    short_mask = (df["signal_base"] == -1) & (df["rsi"] < config.rsi_short_max)

    # Tighter confirmation: MACD histogram aligns
    long_mask = long_mask & (df["macd_hist"] > 0)
    short_mask = short_mask & (df["macd_hist"] < 0)

    df["entry_long"] = long_mask
    df["entry_short"] = short_mask
    df["signal"] = 0
    df.loc[long_mask, "signal"] = 1
    df.loc[short_mask, "signal"] = -1

    return df
