import yfinance as yf


def get_stock_price(ticker: str):
    stock = yf.Ticker(ticker)
    info = stock.info
    print(info)
    return {
        "ticker": ticker,
        "current_price": info.get("currentPrice"),
        "previous_close": info.get("previousClose"),
    }


def fundamentals(ticker: str):
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
        "ticker": ticker,
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "eps": info.get("trailingEps"),
    }


def stock_comparision(tickers: list[str]):
    data = {}
    for ticker in tickers:
        stock_data = get_stock_price(ticker)
        current = stock_data.get("current_price")
        previous = stock_data.get("previous_close")

        if current and previous:
            change_percent = ((current - previous) / previous) * 100
            stock_data["change_percent"] = round(change_percent, 2)

        data[ticker] = stock_data

    return {
        "comparison": data,
        "summary": f"Compared {len(tickers)} stocks"
    }


def get_news(ticker: str):
    stock = yf.Ticker(ticker)
    news = stock.news
    return {
        "ticker": ticker,
        "news": news[:2]
    }
