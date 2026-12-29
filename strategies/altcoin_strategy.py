"""Altcoin strategy: BTC-led relative strength + multi-horizon + liquidity + ATR filter."""
def generate_signal(features: dict) -> str:
    if not features:
        return "HOLD"
    rel_strength = features.get("rel_strength", 1.0)
    btc_trend = features.get("btc_trend", "UP")
    volume = features.get("volume_avg", 0)
    atr_pct = features.get("atr_pct", 2.0)
    multi_horizon = features.get("multi_horizon", "NEUTRAL")

    if (btc_trend == "UP" and multi_horizon == "UP" and 
        rel_strength > 1.08 and volume > 0 and atr_pct < 8.0):
        return "LONG"
    return "HOLD"
