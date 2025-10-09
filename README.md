# Algo Trader - Streamlit + MongoDB Prototype

## What this is
An Algo Trading prototype that:
- Fetches historical data from Yahoo Finance (`yfinance`)
- Runs simple trading strategies (SMA Crossover, RSI)
- Backtests trades and computes equity
- Stores trades into MongoDB
- Visualizes results with Streamlit (charts, equity curve, trades table)

## How to run

1. Start MongoDB locally (Docker example):
   ```bash
   docker run -d -p 27017:27017 --name mongo mongo
