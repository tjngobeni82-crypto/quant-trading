"""Quick unit check for momentum module."""
import pandas as pd
from strategies.momentum.indicators import rsi, macd, atr
from strategies.momentum.signal import generate_signals, MomentumConfig


def make_sample_frame():
    df = pd.DataFrame({
        "timestamp": pd.date_range("2024-01-01", periods=300, freq="H"),
        "open": [10 + i * 0.01 for i in range(300)],
        "high": [11 + i * 0.01 for i in range(300)],
        "low": [9 + i * 0.01 for i in range(300)],
        "close": [10.5 + i * 0.01 for i in range(300)],
        "volume": [100 + i for i in range(300)],
    })
    return df


def test_indicators():
    df = make_sample_frame()
    assert len(rsi(df["close"])) == len(df)
    _, _, hist = macd(df["close"])
    assert len(hist) == len(df)
    assert len(atr(df)) == len(df)


def test_signals():
    df = generate_signals(make_sample_frame(), MomentumConfig())
    assert "entry_long" in df.columns
    assert "entry_short" in df.columns
    assert df["entry_long"].any() or df["entry_short"].any()


if __name__ == "__main__":
    test_indicators()
    test_signals()
    print("momentum strategy checks passed")
