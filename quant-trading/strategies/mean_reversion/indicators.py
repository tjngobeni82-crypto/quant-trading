"""Mean-reversion indicators: Bollinger Bands + RSI + ATR + regime."""
import pandas as pd


def bollinger(series: pd.Series, length: int = 20, mult: float = 2.0):
    sma = series.rolling(length).mean()
    std = series.rolling(length).std(ddof=0)
    upper = sma + mult * std
    lower = sma - mult * std
    return sma, upper, lower


def rsi(series: pd.Series, length: int = 14) -> pd.Series:
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.ewm(alpha=1 / length, min_periods=length, adjust=False).mean()
    avg_loss = loss.ewm(alpha=1 / length, min_periods=length, adjust=False).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))


def atr(df: pd.DataFrame, length: int = 14) -> pd.Series:
    high = df["high"]
    low = df["low"]
    close = df["close"]
    tr1 = high - low
    tr2 = (high - close.shift()).abs()
    tr3 = (low - close.shift()).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / length, adjust=False).mean()


def adx(df: pd.DataFrame, length: int = 14) -> pd.Series:
    high = df["high"]
    low = df["low"]
    close = df["close"]

    plus_dm = high.diff()
    minus_dm = -low.diff()
    plus_dm = plus_dm.where((plus_dm > minus_dm) & (plus_dm > 0), 0)
    minus_dm = minus_dm.where((minus_dm > plus_dm) & (minus_dm > 0), 0)

    tr = pd.concat([high - low, (high - close.shift()).abs(), (low - close.shift()).abs()], axis=1).max(axis=1)
    atr_v = tr.ewm(alpha=1 / length, adjust=False).mean()

    plus_si = 100 * (plus_dm.ewm(alpha=1 / length, adjust=False).mean() / atr_v)
    minus_si = 100 * (minus_dm.ewm(alpha=1 / length, adjust=False).mean() / atr_v)
    dx = 100 * (plus_si - minus_si).abs() / (plus_si + minus_si)
    return dx.ewm(alpha=1 / length, adjust=False).mean()
