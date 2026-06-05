# Quantitative Trading Framework
Smart Money Concepts (SMC) + Algorithmic Execution

## Structure
- `data/` — raw market data, processed datasets, cache
- `strategies/` — SMC logic + risk models
  - `smc/` — PO3, FVG, Order Blocks, Breaker Blocks, POI
  - `risk/` — position sizing, drawdown controls
- `backtesting/` — vectorized/event-driven engine
- `execution/` — broker adapters, order routing
- `notebooks/` — research, visuals, analysis
- `scripts/` — one-off runners, data fetchers
- `logs/` — trade logs, diagnostics
- `config/` — parameters, credentials template

## Usage
1. Install requirements: `pip install -r requirements.txt`
2. Add config: copy `config/settings.example.yaml` → `config/settings.yaml`
3. Run notebook: `notebooks/template.ipynb`
