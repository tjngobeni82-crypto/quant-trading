"""Quick unit check for mean-reversion strategy."""
import pandas as pd
from strategies.mean_reversion.signal import generate_signals


def make_sample_frame():
    df = pd.DataFrame({
        "timestamp": pd.date_range("2024-01-01", periods=200, freq="H"),
        "open": [100 + i * 0.05 for i in range(200)],
        "high": [102 + i * 0.05 for i in range(200)],
        "low": [98 + i * 0.05 for i in range(200)],
        "close": [101 + i * 0.05 for i in range(200)],
        "volume": [1000 + i * 5 for i in range(200)],
    })
    return df


def test_signals():
    df = generate_signals(make_sample_frame())
    assert "entry_long" in df.columns
    assert "entry_short" in df.columns
    assert df["entry_long"].any() or df["entry_short"].any()


if __name__ == "__main__":
    test_signals()
    print("mean reversion checks passed")
