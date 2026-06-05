# Quant Trading Setup — Takeover Instructions

## 1. Environment Setup

```bash
cd C:\Users\ngobeni\Desktop\quant-trading

# Create virtual environment
python -m venv .venv

# Activate
.venv\Scripts\activate

# Install deps
pip install -r requirements.txt
```

## 2. Verify Momentum Strategy

```bash
# Run tests
python -m pytest tests/test_momentum.py -v

# Quick smoke test
python -c "from strategies.momentum.signal import generate_signals; print('momentum OK')"
```

## 3. Strategy 2 Prep

Types available:
- `mean_reversion` — fade spikes, use RSI extremes + Bollinger
- `breakout` — range breakout with volume confirmation
- `smc` — PO3/FVG/OB/BB pure SMC entries

Pick one. I’ll scaffold it in `strategies/<type>/`.

## 4. Backtest Runner

```bash
# Example runner (replace with your data source)
python -c "
import pandas as pd
from strategies.momentum.backtest import run_backtest
df = pd.read_csv('data/processed/sample.csv')
print(run_backtest(df))
"
```

## 5. Next Steps

1. Install deps and verify momentum tests pass
2. Name strategy 2 type
3. Decide broker/data source (yfinance, IB, OANDA, etc.)
4. Move to live config (`config/settings.yaml`)

Project root: `C:\Users\ngobeni\Desktop\quant-trading`
