import argparse
import time
from .orderbook import MarketDepth, ArbitrageScanner, render_ascii_book

def run_demo():
    print("🚀 Initializing polymarket-depth CLOB monitor (Demo Mode)...\n")
    yes_market = MarketDepth("US Fed Interest Rate Cut: March", "token_yes_101")
    no_market = MarketDepth("US Fed Interest Rate Cut: March", "token_no_102")

    # Populate sample L2 depth
    yes_market.bids.update(0.64, 12500)
    yes_market.bids.update(0.63, 24000)
    yes_market.bids.update(0.62, 58000)
    yes_market.asks.update(0.65, 8200)
    yes_market.asks.update(0.66, 19400)
    yes_market.asks.update(0.67, 43000)

    no_market.bids.update(0.33, 11000)
    no_market.asks.update(0.34, 15000)

    print(render_ascii_book(yes_market))
    print("\n🔍 Scanning Cross-Outcome Arbitrage Surface:")
    arb = ArbitrageScanner.evaluate_binary(yes_market, no_market)
    print(f"  YES Ask: ${arb['yes_ask']:.2f} | NO Ask: ${arb['no_ask']:.2f}")
    print(f"  Total Basket Cost: ${arb['total_cost']:.2f}")
    if arb['is_arbitrage']:
        print(f"  🚨 ARBITRAGE DETECTED! Risk-free spread: {arb['profit_margin_pct']}%")
    else:
        print(f"  ⚡ Market Efficient: Total implied probability = {arb['total_cost'] * 100:.1f}%")

def main():
    parser = argparse.ArgumentParser(description="polymarket-depth: Real-time Polymarket CLOB Depth & Arbitrage")
    parser.add_argument("--demo", action="store_true", default=True, help="Run live terminal demo")
    args = parser.parse_args()
    run_demo()

if __name__ == "__main__":
    main()
