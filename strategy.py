def moving_average_strategy(df):
    df = df.copy()

    df["ma50"] = df["Close"].rolling(50).mean()
    df["ma200"] = df["Close"].rolling(200).mean()

    df["signal"] = 0
    df.loc[df["ma50"] > df["ma200"], "signal"] = 1

    df["position"] = df["signal"].shift(1)

    return df   