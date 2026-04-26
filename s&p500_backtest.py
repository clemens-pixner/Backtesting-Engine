import matplotlib.pyplot as plt
import pandas as pd
import yfinance as yf

df = yf.download("^GSPC", start="2015-01-01")

df = df[["Close"]].copy()

df["ma50"] = df["Close"].rolling(50).mean()
df["ma200"] = df["Close"].rolling(200).mean()

df["signal"] = 0
df.loc[df["ma50"] > df["ma200"], "signal"] = 1

df["position"] = df["signal"].shift(1)

df["market_return"] = df["Close"].pct_change()
df["strategy_return"] = df["position"] * df["market_return"]

start_cash = 10_000

df["market_equity"] = start_cash * (1 + df["market_return"]).cumprod()
df["strategy_equity"] = start_cash * (1 + df["strategy_return"]).cumprod()

plt.figure(figsize=(12, 6))
plt.plot(df.index, df["market_equity"], label="Buy & Hold")
plt.plot(df.index, df["strategy_equity"], label="Strategy")
plt.legend()
plt.title("S&P500 Backtest: Moving Average Strategy")
plt.xlabel("Date")
plt.ylabel("Portfolio Value")
plt.show()

