import pandas as pd

data = pd.read_csv("data/eurusd_daily.csv", skiprows=2)
data.columns = ["Date", "Close", "High", "Low", "Open", "Volume"]

data["High"] = pd.to_numeric(data["High"])
data["Low"] = pd.to_numeric(data["Low"])

data["Swing_High"] = False
data["Swing_Low"] = False

for i in range(3, len(data)):

    if (
        data["High"][i] > data["High"][i-1]
        and data["High"][i] > data["High"][i-2]
        and data["High"][i] > data["High"][i-3]
    ):
        data.loc[i, "Swing_High"] = True

    if (
        data["Low"][i] < data["Low"][i-1]
        and data["Low"][i] < data["Low"][i-2]
        and data["Low"][i] < data["Low"][i-3]
    ):
        data.loc[i, "Swing_Low"] = True

swings = data[
    (data["Swing_High"] == True) |
    (data["Swing_Low"] == True)
]

print(swings[["Date", "High", "Low", "Swing_High", "Swing_Low"]].head(20))

# Structure label column
data["Structure"] = ""

last_high = None
last_low = None

for i in data.index:

    # Swing High
    if data.loc[i, "Swing_High"]:
        current_high = data.loc[i, "High"]

        if last_high is not None:
            if current_high > last_high:
                data.loc[i, "Structure"] = "HH"
            else:
                data.loc[i, "Structure"] = "LH"

        last_high = current_high

    # Swing Low
    elif data.loc[i, "Swing_Low"]:
        current_low = data.loc[i, "Low"]

        if last_low is not None:
            if current_low > last_low:
                data.loc[i, "Structure"] = "HL"
            else:
                data.loc[i, "Structure"] = "LL"

        last_low = current_low

        print(
    data[data["Structure"] != ""]
    [["Date", "High", "Low", "Structure"]]
    .head(20)
)

data["Return"] = data["Close"].pct_change()
data["High_Low_Range"] = data["High"] - data["Low"]

# Trend
data["EMA20"] = data["Close"].ewm(span=20).mean()
data["EMA50"] = data["Close"].ewm(span=50).mean()
data["Trend"] = (data["EMA20"] > data["EMA50"]).astype(int)

# Encode Market Structure
structure_map = {
    "HH": 0,
    "HL": 1,
    "LH": 2,
    "LL": 3
}
data["Structure_Encoded"] = data["Structure"].map(structure_map)

# Target
data["Target"] = (data["Close"].shift(-3) > data["Close"]).astype(int)

# Remove empty rows
data = data.dropna()

data.to_csv("data/market_structure_realtime.csv", index=False)
print("Market structure file saved!")