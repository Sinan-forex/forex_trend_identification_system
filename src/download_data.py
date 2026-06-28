import yfinance as yf
import pandas as pd

print("Downloading EUR/USD data...")

data = yf.download(
    "EURUSD=X",
    start="2015-01-01",
    interval="1d"
)

data.to_csv("data/eurusd_daily.csv")

print(data.head())
print("\nData saved successfully!")