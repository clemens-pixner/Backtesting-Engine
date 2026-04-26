import data
print(data.__file__)

import matplotlib.pyplot as plt

import data
import strategy
import backtest

df = data.load_data("^GSPC", start="2015-01-01")

df = strategy.moving_average_strategy(df)

df = backtest.run_backtest(df)

plt.figure(figsize=(12, 6))
plt.plot(df.index, df["market_equity"], label="Buy & Hold")
plt.plot(df.index, df["strategy_equity"], label="Strategy")
plt.legend()
plt.title("S&P500 Backtest: Moving Average Strategy")
plt.xlabel("Date")
plt.ylabel("Portfolio Value")
plt.show()