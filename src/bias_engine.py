import pandas as pd

df = pd.read_csv("data/market_structure.csv")

last_structure = df["Structure"].dropna().iloc[-1]

if last_structure in ["HH", "HL"]:
    bias = "Bullish"
elif last_structure in ["LH", "LL"]:
    bias = "Bearish"
else:
    bias = "Neutral"


print("Last Structure:", last_structure)
print("Current Market Bias:", bias)