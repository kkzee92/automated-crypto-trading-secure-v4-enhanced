# Strategy Notes (v4 Enhanced)

## BTC
Trend-following with dual moving averages, multi-horizon regime (short/mid/long), RSI and StochRSI proxy filters, and ATR-based volatility gate. Suitable for medium risk. ATR adjusts position sizing dynamically.

## ETH
Aligned to BTC trend with multi-horizon confirmation, tighter RSI bounds, and ATR filter. Can incorporate funding rates and gas price filters in extensions. Slightly reduced sizing vs BTC.

## Altcoins
Requires BTC support, multi-horizon UP, relative strength > 1.08, and liquidity filter via average volume. Higher ATR threshold avoided. Higher risk — significantly smaller size (15-35% equivalent).

## Stablecoins
Primarily monitoring for depeg events (deviation thresholds). Selective yield only when protocol risk score is very low and peg stable.

## DeFi
Strict risk score (<20), TVL stability gates, and ATR limits. Small sizes only. Monitor for impermanent loss, smart contract risk, and on-chain anomalies.

All strategies are independent, use ATR for volatility awareness, multi-horizon for regime detection, and can be enhanced with additional indicators (MACD, Bollinger, VWAP proxies, on-chain data via public APIs).
