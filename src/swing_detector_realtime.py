import pandas as pd

data = pd.read_csv("data/eurusd_daily.csv", skiprows=2)

data.columns = ["Date", "Close", "High", "Low", "Open", "Volume"]

print(data.head())
print("\nTotal rows:", len(data))
print("\nColumns:")
print(data.columns)

import pandas as pd

data = pd.read_csv("data/eurusd_daily.csv", skiprows=2)
data.columns = ["Date", "Close", "High", "Low", "Open", "Volume"]

# Convert columns to numbers
data["High"] = pd.to_numeric(data["High"])
data["Low"] = pd.to_numeric(data["Low"])

# Create new columns
data["Swing_High"] = False
data["Swing_Low"] = False


# Detect swings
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
       

print(data[["Date", "High", "Low", "Swing_High", "Swing_Low"]].head(20))

print("\nSwing High count:", data["Swing_High"].sum())
print("Swing Low count:", data["Swing_Low"].sum())