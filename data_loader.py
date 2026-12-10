import yfinance as yf

def get_prices(symbol, period="3mo"):
    return yf.Ticker(symbol + ".NS").history(period=period)

if __name__ == "__main__":
    print(get_prices("TCS").tail())