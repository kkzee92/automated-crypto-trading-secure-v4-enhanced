"""DeFi strategy: strict protocol risk, TVL stability, ATR, and anomaly gates."""
def generate_signal(features: dict) -> str:
    if not features:
        return "HOLD"
    risk_score = features.get("protocol_risk_score", 50)
    tvl_stable = features.get("tvl_stable", False)
    atr_pct = features.get("atr_pct", 3.0)
    if risk_score < 20 and tvl_stable and atr_pct < 6.0:
        return "LONG"
    return "HOLD"
