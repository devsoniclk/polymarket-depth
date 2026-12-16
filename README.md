# polymarket-depth 📊

[![Follow on GitHub](https://img.shields.io/github/followers/devsoniclk?label=Follow%20%40devsoniclk&style=social)](https://github.com/devsoniclk)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-green.svg)](https://python.org)

> **L2 orderbook depth model and cross-outcome probability arbitrage scanner for Polymarket CLOB.**

---

### Key Capabilities

- **CLOB Depth Model**: Keeps bid and ask levels per outcome token and reports best bid, best ask, spread and implied probability. You feed it price level updates; a live Polymarket WebSocket client is not included yet.
- **Dutch-Book Arbitrage Scanner**: Detects pricing inefficiencies where $\sum P(\text{outcomes}) < 1.00$, allowing risk-free synthetic baskets.
- **Terminal Orderbook Visualizer**: Zero-dependency, lightweight ASCII visualizer for low-latency terminal monitoring.

---

### Installation

```bash
pip install "git+https://github.com/devsoniclk/polymarket-depth.git"
```

---

### Terminal Visualizer

```bash
polymarket-depth --demo
```

The demo uses a built-in sample book, not live market data.

```

┌────────────────────────────────────────────────────────┐
│ MARKET: US Fed Interest Rate Cut: March                │
├──────────────────────────┬─────────────────────────────┤
│ BIDS (BUY)               │ ASKS (SELL)                 │
│ Price       Size         │ Price       Size            │
├──────────────────────────┼─────────────────────────────┤
│ $0.64     12500.0        │ $0.65      8200.0           │
│ $0.63     24000.0        │ $0.66     19400.0           │
│ $0.62     58000.0        │ $0.67     43000.0           │
├──────────────────────────┴─────────────────────────────┤
│ Spread: 1.0¢ | Implied Prob: 64.5%                     │
└────────────────────────────────────────────────────────┘

```

---

### Programmatic Usage

```python
from polymarket_depth import MarketDepth, ArbitrageScanner

yes_book = MarketDepth("US Election", "token_yes")
no_book = MarketDepth("US Election", "token_no")

yes_book.asks.update(0.48, 5000)
no_book.asks.update(0.49, 5000)

# Evaluate Dutch-book arbitrage condition
arb = ArbitrageScanner.evaluate_binary(yes_book, no_book)
if arb["is_arbitrage"]:
    print(f"Arbitrage found! Risk-free margin: {arb['profit_margin_pct']}%")
```

---

### License
MIT License. Maintained by [Lakshitha Dananjaya](https://github.com/devsoniclk).
