def rsi_strategy(df, period=14, low=30, high=70):
    delta = df['Close'].diff()
    gain = delta.clip(lower=0).rolling(period).mean()
    loss = -delta.clip(upper=0).rolling(period).mean()
    rs = gain / loss.replace(0, 1e-9)
    df['RSI'] = 100 - (100 / (1 + rs))
    df['Signal'] = 0
    df.loc[df['RSI'] < low, 'Signal'] = 1
    df.loc[df['RSI'] > high, 'Signal'] = -1
    df['Trade'] = df['Signal'].diff().fillna(0).astype(int)
    return df
