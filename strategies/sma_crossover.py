def sma_strategy(df, short=20, long=50):
    df['SMA_Short'] = df['Close'].rolling(short).mean()
    df['SMA_Long'] = df['Close'].rolling(long).mean()
    df['Signal'] = 0
    df.loc[df['SMA_Short'] > df['SMA_Long'], 'Signal'] = 1
    df['Trade'] = df['Signal'].diff().fillna(0).astype(int)
    return df
