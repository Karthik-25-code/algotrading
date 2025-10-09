from db.mongo import save_trade

def run_backtest(df, initial_cash=10000, symbol="AAPL"):
    cash, pos = initial_cash, 0
    trades, equity = [], []

    for idx, row in df.iterrows():
        price = row['Close']
        trade = int(row.get('Trade', 0))

        if trade == 1 and pos == 0:  # Buy
            shares = int(cash // price)
            if shares > 0:
                cash -= shares * price
                pos += shares
                trade_doc = {
                    "Time": str(idx),
                    "Symbol": symbol,
                    "Side": "BUY",
                    "Price": float(price),
                    "Shares": shares,
                    "PnL": 0.0
                }
                save_trade(trade_doc)
                trades.append(trade_doc)

        elif trade == -1 and pos > 0:  # Sell
            cash += pos * price
            trade_doc = {
                "Time": str(idx),
                "Symbol": symbol,
                "Side": "SELL",
                "Price": float(price),
                "Shares": pos,
                "PnL": 0.0
            }
            save_trade(trade_doc)
            trades.append(trade_doc)
            pos = 0

        equity.append(cash + pos * price)

    df['Equity'] = equity
    return df, trades
