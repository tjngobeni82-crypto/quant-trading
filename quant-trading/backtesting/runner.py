"""Unified backtest runner for momentum and mean-reversion strategies."""
from typing import Dict, Tuple

import pandas as pd

from strategies.mean_reversion.backtest import run_backtest as run_mr_backtest
from strategies.momentum.backtest import run_backtest as run_mom_backtest


def compare_strategies(df: pd.DataFrame, initial_equity: float = 100_000.0) -> Tuple[pd.DataFrame, Dict]:
    _, mom_summary = run_mom_backtest(df, initial_equity=initial_equity)
    _, mr_summary = run_mr_backtest(df, initial_equity=initial_equity)

    comparison = pd.DataFrame([mom_summary, mr_summary], index=["momentum", "mean_reversion"])
    overview = {
        "momentum": mom_summary,
        "mean_reversion": mr_summary,
        "comparison": comparison.to_dict(),
    }
    return comparison, overview


if __name__ == "__main__":
    import json
    from strategies.mean_reversion.signal import generate_signals as gen_mr
    from strategies.momentum.signal import generate_signals as gen_mom

    df = pd.read_csv("data/processed/sample.csv", parse_dates=["timestamp"])
    if "timestamp" not in df.columns:
        df = pd.read_csv("data/processed/sample.csv")

    comp, overview = compare_strategies(df)
    print(comp)
    print("\nOverview keys:", list(overview.keys()))
