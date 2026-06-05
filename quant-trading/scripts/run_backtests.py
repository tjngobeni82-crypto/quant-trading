"""Compare momentum vs mean-reversion strategies."""
from backtesting.runner import compare_strategies
import pandas as pd

if __name__ == "__main__":
    df = pd.read_csv("data/processed/sample.csv", parse_dates=["timestamp"])
    comparison, overview = compare_strategies(df)
    print(comparison)
    print("\nOverview keys:", list(overview.keys()))
