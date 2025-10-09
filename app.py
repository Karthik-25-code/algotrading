import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import date, timedelta

from data.historical import fetch_data
from strategies.sma_crossover import sma_strategy
from strategies.rsi import rsi_strategy
from backtest.simple_backtest import run_backtest
from db.mongo import get_trades

st.set_page_config(page_title='Algo Trader Prototype', layout='wide')
st.title('Algo Trader — Streamlit + MongoDB')

# Sidebar controls
st.sidebar.header('Controls')
ticker = st.sidebar.text_input('Ticker (yfinance)', value='AAPL')
today = date.today()
default_start = today - timedelta(days=365)
start_date = st.sidebar.date_input('Start date', default_start)
end_date = st.sidebar.date_input('End date', today)
interval = st.sidebar.selectbox('Interval', ['1d', '1wk', '1mo'], index=0)
strategy = st.sidebar.selectbox('Strategy', ['SMA Crossover', 'RSI'])
run_button = st.sidebar.button('Fetch & Run')

if run_button:
    df = fetch_data(ticker, str(start_date), str(end_date), interval)
    if df.empty:
        st.error("No data returned. Try another ticker or dates.")
    else:
        if strategy == "SMA Crossover":
            df = sma_strategy(df)
        else:
            df = rsi_strategy(df)

        result_df, trades = run_backtest(df, initial_cash=10000, symbol=ticker)

        # Price chart
        fig = go.Figure()
        fig.add_trace(go.Candlestick(
            x=result_df.index, open=result_df['Open'], high=result_df['High'],
            low=result_df['Low'], close=result_df['Close'], name='Price'
        ))
        buys = result_df[result_df['Trade'] == 1]
        sells = result_df[result_df['Trade'] == -1]
        fig.add_trace(go.Scatter(x=buys.index, y=buys['Close'], mode='markers',
                                 marker=dict(color='green', size=10), name='Buy'))
        fig.add_trace(go.Scatter(x=sells.index, y=sells['Close'], mode='markers',
                                 marker=dict(color='red', size=10), name='Sell'))
        st.plotly_chart(fig, use_container_width=True)

        # Equity curve
        st.subheader("Equity Curve")
        st.line_chart(result_df['Equity'])

        # Trades from DB
        st.subheader("Trades stored in MongoDB")
        db_trades = get_trades(symbol=ticker)
        if db_trades:
            st.dataframe(pd.DataFrame(db_trades))
        else:
            st.write("No trades stored in DB yet.")