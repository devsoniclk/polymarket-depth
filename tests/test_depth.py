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


def test_empty_book_has_no_spread_or_probability():
    book = MarketDepth("Empty", "t")
    assert book.spread() is None
    assert book.implied_probability() is None


def test_one_sided_book_uses_the_quoted_side_only():
    book = MarketDepth("Bids only", "t")
    book.bids.update(0.64, 100)
    # The empty ask side must not be treated as an ask at $1.00.
    assert book.spread() is None
    assert book.implied_probability() == 0.64

    book = MarketDepth("Asks only", "t")
    book.asks.update(0.30, 100)
    assert book.implied_probability() == 0.30


def test_rendered_book_lines_have_equal_width():
    from polymarket_depth.orderbook import render_ascii_book

    for setup in ((), ((0.64, 10),), ((0.645, 12500), (0.6, 1))):
        book = MarketDepth("Width check", "t")
        for price, size in setup:
            book.bids.update(price, size)
            book.asks.update(price + 0.01, size)
        widths = {len(line) for line in render_ascii_book(book).splitlines()}
        assert len(widths) == 1, widths
