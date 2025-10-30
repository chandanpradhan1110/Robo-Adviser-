import yfinance as yf
import pandas as pd

def simulate_backtest(assets):
    data = {}
    for asset in assets:
        df = yf.download(asset, period="1y")
        data[asset] = df["Adj Close"]
    return pd.DataFrame(data)