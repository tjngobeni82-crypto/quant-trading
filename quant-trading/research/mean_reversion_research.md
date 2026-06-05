# Mean Reversion Strategy — Research Brief

## 1. Core Premise
Price tends to revert to a statistical mean after extreme moves. Works best in:
- Range-bound markets
- FX majors, large-cap equities
- Lower timeframes for intraday, higher TF for swing

## 2. Indicator Set
| Indicator | Purpose | Typical Params |
|-----------|---------|----------------|
| Bollinger Bands | Mean + std bands | 20, 2.0 |
| RSI | Overbought/oversold | 14 |
| ATR | Stop/position sizing | 14 |
| Volume | Spike confirmation | 20 SMA filter |

## 3. Entry Logic
- Long: close below lower BB + RSI < 30 + volume spike vs 20-bar avg
- Short: close above upper BB + RSI > 70 + volume spike vs 20-bar avg

## 4. Exits
- Target: middle band (20 SMA)
- Stop: ATR-based (1.5x ATR beyond entry)
- Time stop: 5–10 bars if neither hit

## 5. Risk Requirements
- Position size from ATR stop distance
- Daily loss limit: 1–2%
- Max concurrent trades: 3

## 6. Pitfalls
- Fails in strong trends (price rides bands)
- Needs volume confirmation to avoid traps
- Repainting risk on intrabar signals — use confirmed close

## 7. Implementation Notes
- Use `ta` library for BB/RSI/ATR
- Require confirmed bar close before entry
- Filter with regime detector (ADX < 25 = range-bound)

## 8. Prototype Files
- `strategies/mean_reversion/indicators.py`
- `strategies/mean_reversion/signal.py`
- `strategies/mean_reversion/backtest.py`
- `tests/test_mean_reversion.py`
