#!/usr/bin/env python3
"""
Enhanced Automated Crypto Trading Information System v4
Educational framework — Paper trading recommended by default.
Supports multiple asset classes with independent risk gates and refined indicators.
"""
import os
import argparse
from dotenv import load_dotenv
import structlog
import pandas as pd
import numpy as np

from data_collectors.market_data import fetch_ohlcv_df
from strategies.btc_strategy import generate_signal as btc_signal
from strategies.eth_strategy import generate_signal as eth_signal
from strategies.altcoin_strategy import generate_signal as alt_signal
from strategies.stablecoin_strategy import generate_signal as stable_signal
from strategies.defi_strategy import generate_signal as defi_signal
from core.risk_manager import RiskManager
from security.audit_logger import log_event
from security.key_manager import KeyManager

load_dotenv()
log = structlog.get_logger()

def compute_atr(df, period=14):
    if df is None or len(df) < period + 1:
        return 1.0
    high = df["high"]
    low = df["low"]
    close = df["close"]
    tr = np.maximum(high - low, np.maximum(abs(high - close.shift()), abs(low - close.shift())))
    atr = tr.rolling(period).mean().iloc[-1]
    return float(atr / close.iloc[-1] * 100) if close.iloc[-1] > 0 else 1.0

def compute_stoch_rsi(series, period=14):
    rsi = compute_rsi(series, period)
    # Simplified StochRSI proxy
    return min(max(rsi, 0), 100)

def compute_features(df):
    if df is None or df.empty or len(df) < 20:
        return {}
    close = df["close"]
    ma50 = float(close.rolling(50).mean().iloc[-1]) if len(df) >= 50 else float(close.mean())
    ma200 = float(close.rolling(200).mean().iloc[-1]) if len(df) >= 200 else float(close.mean())
    short_ma = float(close.rolling(20).mean().iloc[-1]) if len(df) >= 20 else float(close.mean())
    multi_horizon = "UP" if short_ma > ma50 > ma200 else ("DOWN" if short_ma < ma50 < ma200 else "NEUTRAL")
    features = {
        "close": float(close.iloc[-1]),
        "ma50": ma50,
        "ma200": ma200,
        "volatility": float(close.pct_change().std() * 100) if len(df) > 1 else 1.0,
        "rsi": float(compute_rsi(close)),
        "stoch_rsi": float(compute_stoch_rsi(close)),
        "atr_pct": compute_atr(df),
        "btc_trend": "UP" if close.iloc[-1] > ma50 else "DOWN",
        "multi_horizon": multi_horizon,
        "peg_deviation": 0.0,
        "protocol_risk_score": 18,
        "tvl_stable": True,
        "rel_strength": 1.05,
        "volume_avg": float(df["volume"].rolling(20).mean().iloc[-1]) if "volume" in df.columns else 0.0,
    }
    return features

def compute_rsi(series, period=14):
    delta = series.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss.replace(0, np.nan)
    rsi = 100 - (100 / (1 + rs))
    return rsi.iloc[-1] if not rsi.empty else 50.0

def main():
    parser = argparse.ArgumentParser(description="Crypto Trading Info System v4 (Paper Mode)")
    parser.add_argument("--paper", action="store_true", default=True)
    parser.add_argument("--asset", type=str, default="BTC")
    parser.add_argument("--symbol", type=str, default="BTC/USDT")
    parser.add_argument("--exchange", type=str, default="binance")
    args = parser.parse_args()

    log.info("Starting system", mode="paper", asset=args.asset, symbol=args.symbol, version="v4")
    log_event("system_start", {"asset": args.asset, "paper": True, "version": "v4-enhanced"})

    print("WARNING: Educational software only. Not financial advice. Trade at your own risk.")
    print(f"Paper mode | Asset class: {args.asset} | Symbol: {args.symbol} | Version: v4\n")

    try:
        km = KeyManager()
        if os.getenv("EXCHANGE_API_KEY"):
            km.validate_least_privilege()
    except Exception as e:
        log.warning("Key check skipped or failed (expected in pure paper mode)", error=str(e))

    try:
        df = fetch_ohlcv_df(args.exchange, args.symbol, timeframe="1h", limit=300)
        if df is None or df.empty:
            print("No market data retrieved.")
            return

        latest = compute_features(df)
        if not latest:
            print("Insufficient data for features.")
            return

        risk_mgr = RiskManager()
        capital = 10000.0

        asset = args.asset.upper()
        if asset in ("BTC", "BITCOIN"):
            signal = btc_signal(latest)
        elif asset in ("ETH", "ETHEREUM"):
            signal = eth_signal(latest)
        elif asset in ("ALT", "ALTCOIN"):
            signal = alt_signal(latest)
        elif asset in ("STABLE", "STABLECOIN"):
            signal = stable_signal(latest)
        elif asset in ("DEFI",):
            signal = defi_signal(latest)
        else:
            signal = "HOLD"

        size = 0.0
        allowed = False
        proposed_size = capital * 0.025 / max(latest["atr_pct"], 0.5)
        if signal in ("LONG", "SHORT") and risk_mgr.check_order(args.symbol, proposed_size, capital, 0.0, latest["atr_pct"]):
            size = proposed_size
            allowed = True

        log_event("signal_generated", {"signal": signal, "size": size, "asset": args.asset, "allowed": allowed, "rsi": latest["rsi"], "atr_pct": latest["atr_pct"], "multi_horizon": latest["multi_horizon"]})
        print(f"Signal: {signal}")
        print(f"RSI: {latest['rsi']:.1f} | StochRSI: {latest['stoch_rsi']:.1f} | ATR%: {latest['atr_pct']:.2f} | Multi-horizon: {latest['multi_horizon']}")
        print(f"Suggested paper size (ATR-risk-adjusted): {size:.2f} (of {capital} paper capital)")
        print(f"Risk gates: {risk_mgr.status()}")
        print("Kill switch ready. All operations paper-only by default.")
        print("\nSee strategies/ and security/ for full modular components.")

    except Exception as e:
        log.error("Runtime error", error=str(e))
        print(f"Error (safe fallback): {e}")

if __name__ == "__main__":
    main()
