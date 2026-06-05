"""Mean-reversion strategy with Bollinger + RSI + volume filter."""
from dataclasses import dataclass
from typing import Optional

import pandas as pd

from strategies.mean_reversion.indicators import bollinger, rsi, atr, adx


@dataclass
class MeanReversionConfig:
    bb_length: int = 20
    bb_mult: float = 2.0
    rsi_length: int = 14
    rsi_long_max: float = 30.0
    rsi_short_min: float = 70.0
    atr_length: int = 14
    atr_stop_mult: float = 1.5
    adx_max: float = 25.0
    volume_ma_length: int = 20


def generate_signals(df: pd.DataFrame, config: Optional[MeanReversionConfig] = None) -> pd.DataFrame:
    if config is None:
        config = MeanReversionConfig()

    df = df.copy()
    close = df["close"]

    sma, upper, lower = bollinger(close, config.bb_length, config.bb_mult)
    df["bb_sma"] = sma
    df["bb_upper"] = upper
    df["bb_lower"] = lower
    df["rsi"] = rsi(close, config.rsi_length)
    df["atr"] = atr(df, config.atr_length)
    df["adx"] = adx(df, 14)
    df["volume_ma"] = df["volume"].rolling(config.volume_ma_length).mean()
    df["volume_spike"] = df["volume"] > df["volume_ma"]

    long = (
        (close < lower)
        & (df["rsi"] < config.rsi_long_max)
        & (df["volume_spike"])
        & (df["adx"] < config.adx_max)
    )
    short = (
        (close > upper)
        & (df["rsi"] > config.rsi_short_min)
        & (df["volume_spike"])
        & (df["adx"] < config.adx_max)
    )

    df["entry_long"] = long
    df["entry_short"] = short
    df["signal"] = 0
    df.loc[long, "signal"] = 1
    df.loc[short, "signal"] = -1

    df["long_stop"] = close - config.atr_stop_mult * df["atr"]
    df["long_target"] = sma
    df["short_stop"] = close + config.atr_stop_mult * df["atr"]
    df["short_target"] = sma

    return df
