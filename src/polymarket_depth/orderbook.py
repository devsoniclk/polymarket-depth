import json
import time
from typing import List, Dict, Any, Tuple

class OrderBookSide:
    def __init__(self, is_bids: bool = True):
        self.is_bids = is_bids
        # price -> size
        self.levels: Dict[float, float] = {}

    def update(self, price: float, size: float):
        if size <= 0:
            self.levels.pop(price, None)
        else:
            self.levels[price] = size

    def get_top(self, depth: int = 5) -> List[Tuple[float, float]]:
        sorted_prices = sorted(self.levels.keys(), reverse=self.is_bids)
        return [(p, self.levels[p]) for p in sorted_prices[:depth]]

class MarketDepth:
    def __init__(self, market_name: str, token_id: str):
        self.market_name = market_name
        self.token_id = token_id
        self.bids = OrderBookSide(is_bids=True)
        self.asks = OrderBookSide(is_bids=False)

    def best_bid(self) -> float:
        top = self.bids.get_top(1)
        return top[0][0] if top else 0.0

    def best_ask(self) -> float:
        top = self.asks.get_top(1)
        return top[0][0] if top else 1.0

    def spread(self) -> float:
        return max(0.0, self.best_ask() - self.best_bid())

    def implied_probability(self) -> float:
        bb, ba = self.best_bid(), self.best_ask()
        return (bb + ba) / 2.0 if (bb and ba) else bb or ba

class ArbitrageScanner:
    """Scans complementary prediction outcomes for Dutch-Book mispricing."""
    @staticmethod
    def evaluate_binary(yes_depth: MarketDepth, no_depth: MarketDepth) -> Dict[str, Any]:
        yes_ask = yes_depth.best_ask()
        no_ask = no_depth.best_ask()
        total_cost = yes_ask + no_ask

        # If you can buy YES + NO for < $1.00, risk-free profit on resolution
        is_arb = total_cost < 0.99
        profit_pct = (1.0 - total_cost) * 100 if is_arb else 0.0

        return {
            "yes_ask": yes_ask,
            "no_ask": no_ask,
            "total_cost": round(total_cost, 4),
            "is_arbitrage": is_arb,
            "profit_margin_pct": round(profit_pct, 2)
        }

def render_ascii_book(book: MarketDepth, depth: int = 6) -> str:
    lines = []
    lines.append(f"┌────────────────────────────────────────────────────────┐")
    lines.append(f"│ MARKET: {book.market_name[:44]:<46} │")
    lines.append(f"├──────────────────────────┬─────────────────────────────┤")
    lines.append(f"│ BIDS (BUY)               │ ASKS (SELL)                 │")
    lines.append(f"│ Price       Size         │ Price       Size            │")
    lines.append(f"├──────────────────────────┼─────────────────────────────┤")
    
    bids = book.bids.get_top(depth)
    asks = book.asks.get_top(depth)
    
    for i in range(max(len(bids), len(asks), 1)):
        b_str = f"${bids[i][0]:.2f}    {bids[i][1]:>8.1f}" if i < len(bids) else " " * 24
        a_str = f"${asks[i][0]:.2f}    {asks[i][1]:>8.1f}" if i < len(asks) else " " * 24
        lines.append(f"│ {b_str:<24} │ {a_str:<27} │")

    lines.append(f"├──────────────────────────┴─────────────────────────────┤")
    spread_cents = book.spread() * 100
    prob = book.implied_probability() * 100
    lines.append(f"│ Spread: {spread_cents:.1f}¢ | Implied Prob: {prob:.1f}%                     │")
    lines.append(f"└────────────────────────────────────────────────────────┘")
    return "\n".join(lines)
