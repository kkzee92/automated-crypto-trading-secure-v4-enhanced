"""BTC strategy: dual MA + multi-horizon + RSI/StochRSI proxy + ATR volatility filter."""
def generate_signal(features: dict) -> str:
    if not features:
        return "HOLD"
    close = features.get("close", 0)
    ma50 = features.get("ma50", close)
    ma200 = features.get("ma200", close)
    rsi = features.get("rsi", 50)
    stoch_rsi = features.get("stoch_rsi", 50)
    atr_pct = features.get("atr_pct", 1.0)
    multi_horizon = features.get("multi_horizon", "NEUTRAL")

    if (close > ma50 > ma200 and multi_horizon == "UP" and 
        rsi < 68 and stoch_rsi < 80 and atr_pct < 4.5):
        return "LONG"
    elif (close < ma50 < ma200 and multi_horizon == "DOWN" and 
          rsi > 32 and stoch_rsi > 20):
        return "SHORT"
    return "HOLD"
