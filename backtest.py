def run_backtest(df, start_cash=10_000):
    df = df.copy()
    
    df["market_return"] = df["Close"].pct_change()
    df["strategy_return"] = df["position"] * df["market_return"]

    df["market_equity"] = start_cash * (1 + df["market_return"]).cumprod()
    df["strategy_equity"] = start_cash * (1 + df["strategy_return"]).cumprod()

    return df

