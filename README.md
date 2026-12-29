# Automated Cryptocurrency Trading Information System v4 (Enhanced)

**Educational and research framework only. Not financial advice. Use at your own risk. Prefer paper trading. Automated trading can lead to total loss of capital.**

Enhanced modular architecture for automated cryptocurrency trading information systems, with comprehensive **zero-trust cyber and data security architecture**, independent risk controls, adaptive multi-factor strategies by asset class type (BTC, ETH, Altcoins, Stablecoins, DeFi), advanced anomaly detection, multi-horizon analysis, and immutable audit trails.

Builds on v3 and prior versions, incorporating AI-agent harness / security-gate best practices (least privilege, CI gates, immutable audit logs, kill switches, encryption-at-rest notes).

## Key Principles
- Paper trading / simulation first (no live orders by default)
- Least-privilege API keys (trade + read only; **never withdrawal**)
- Secrets never in code or git (environment variables or secrets manager only)
- Layered zero-trust security: continuous verification, IP whitelist, audit logs, encryption, independent risk gates, kill switches, anomaly detection
- Risk controls completely independent of strategy logic
- Asset-class specific adaptive strategies with volatility-adjusted (ATR) sizing, multi-horizon regime filters, and relative strength
- Continuous monitoring, anomaly detection, and structured audit logging

## Architecture Overview
- `security/`: Key management (env-only + validation), audit logging, detailed zero-trust architecture docs, encryption helpers notes
- `strategies/`: BTC, ETH, Altcoin, Stablecoin, DeFi specific modules with enhanced indicators (dual MA, RSI, ATR, multi-horizon, StochRSI proxy, relative strength, on-chain proxies)
- `data_collectors/`: Public market data ingestion via CCXT (no auth required for public endpoints)
- `core/`: Advanced independent risk manager (position limits, daily loss, kill switch, correlation, volatility/ATR gates, anomaly size checks)
- `docs/`: Strategy notes, security details, and threat models
- `main.py`: Entry point for paper-mode signal generation and simulation across asset classes with richer feature engineering

## Asset Class Strategies (Enhanced Adaptive v4)
| Asset Class | Typical Approach | Risk Level | Key Filters | Sizing Notes |
|-------------|------------------|------------|-------------|--------------|
| BTC        | Trend following (dual MA, multi-horizon, momentum, RSI/StochRSI) + regime + ATR | Medium | Volume, multi-TF, volatility percentile, ATR | Moderate, ATR-vol-adjusted |
| ETH        | BTC-aligned + beta adjustment + gas/on-chain filters + multi-horizon | Medium-High | BTC trend support, funding rate, ATR | Slightly smaller than BTC |
| Altcoins   | BTC-led filters, relative strength >1.08, liquidity, multi-horizon | High | Min volume, avoid thin books, correlation, high ATR | 15-35% of BTC equivalent |
| Stablecoins| Peg monitoring (deviation <0.5%) + selective yield on audited venues | Low | Deviation alerts, protocol score | Minimal exposure |
| DeFi       | Protocol health (TVL proxy, audits, APY vs risk score, anomaly) | High | On-chain anomalies, IL monitoring, ATR | Strict gates, very small size |

## Getting Started
1. Clone the repo: `git clone https://github.com/kkzee92/automated-crypto-trading-secure-v4-enhanced.git`
2. `pip install -r requirements.txt`
3. Set environment variables only if needed for authenticated endpoints (never commit them)
4. Run in paper mode: `python main.py --paper --asset BTC --symbol BTC/USDT`

See `security/ARCHITECTURE.md`, `docs/STRATEGIES.md`, and individual strategy files for details.

**Disclaimer:** Past performance is not indicative of future results. Crypto markets are highly volatile. This is an educational project. Always paper-trade extensively and never risk capital you cannot afford to lose. No live trading is enabled by default.
