"""Stablecoin strategy: strict peg monitoring + low risk score for yield."""
def generate_signal(features: dict) -> str:
    if not features:
        return "HOLD"
    peg_dev = abs(features.get("peg_deviation", 0.0))
    risk_score = features.get("protocol_risk_score", 50)
    if peg_dev < 0.005 and risk_score < 25:
        return "LONG"  # selective yield
    elif peg_dev > 0.02:
        return "SHORT"  # depeg alert / exit
    return "HOLD"
