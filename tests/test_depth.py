from polymarket_depth.orderbook import MarketDepth, ArbitrageScanner

def test_orderbook_depth():
    book = MarketDepth("Test Market", "token_1")
    book.bids.update(0.50, 100)
    book.asks.update(0.52, 200)
    assert book.best_bid() == 0.50
    assert book.best_ask() == 0.52
    assert round(book.spread(), 2) == 0.02

def test_arbitrage_detector():
    yes_book = MarketDepth("Election", "yes")
    no_book = MarketDepth("Election", "no")
    
    # Mispriced market: YES=0.45, NO=0.50 -> sum = 0.95 (5% arb)
    yes_book.asks.update(0.45, 1000)
    no_book.asks.update(0.50, 1000)

    arb = ArbitrageScanner.evaluate_binary(yes_book, no_book)
    assert arb["is_arbitrage"] is True
    assert arb["profit_margin_pct"] == 5.0
