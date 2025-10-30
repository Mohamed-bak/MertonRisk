
import pandas as pd
import numpy as np
try:
    import yfinance as yf
except Exception:
    yf = None

def fetch_market_data(ticker: str, start: str, end: str):
    if yf is None:
        raise RuntimeError("yfinance not installed. Please install from requirements.txt")
    df = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if df.empty:
        raise ValueError("No data returned for ticker/date range.")
    df = df.rename(columns={"Close":"close"})
    df["ret"] = np.log(df["close"]).diff()
    ann_vol = df["ret"].std() * np.sqrt(252)
    last_price = df["close"].iloc[-1]
    return {"prices": df, "last_price": float(last_price), "equity_vol_annual": float(ann_vol)}

def manual_equity_inputs(equity_value: float, equity_vol_annual: float):
    return {"last_price": float(equity_value), "equity_vol_annual": float(equity_vol_annual)}
