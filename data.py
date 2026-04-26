import yfinance as yf

def load_data(ticker, start):
    df = yf.download(ticker, start=start, auto_adjust=True)
    df = df[["Close"]].copy()
    return df