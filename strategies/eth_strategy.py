"""ETH strategy: BTC-aligned with multi-horizon, ATR, and beta adjustment."""
def generate_signal(features: dict) -> str:
    if not features:
        return "HOLD"
    btc_trend = features.get("btc_trend", "UP")
    rsi = features.get("rsi", 50)
    atr_pct = features.get("atr_pct", 1.5)
    multi_horizon = features.get("multi_horizon", "NEUTRAL")

    if btc_trend == "UP" and multi_horizon == "UP" and rsi < 62 and atr_pct < 5.0:
        return "LONG"
    elif btc_trend == "DOWN" and multi_horizon == "DOWN" and rsi > 38:
        return "SHORT"
    return "HOLD"
