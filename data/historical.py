import yfinance as yf
import pandas as pd

def fetch_data(symbol='AAPL', start='2023-01-01', end=None, interval='1d'):
    if end is None:
        end = pd.Timestamp.today().strftime('%Y-%m-%d')
    try:
        df = yf.download(symbol, start=start, end=end, interval=interval, progress=False)
        if df.empty:
            return pd.DataFrame()
        return df[['Open','High','Low','Close','Volume']].dropna()
    except Exception as e:
        print("Error fetching data:", e)
        return pd.DataFrame()
