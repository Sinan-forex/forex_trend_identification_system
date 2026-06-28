import joblib
import pandas as pd

model = joblib.load("models/model.pkl")

df = pd.read_csv("data/eurusd_daily.csv",skiprows=[1])


print(df.dtypes)

df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
df["High"] = pd.to_numeric(df["High"], errors="coerce")
df["Low"] = pd.to_numeric(df["Low"], errors="coerce")
df["Open"] = pd.to_numeric(df["Open"], errors="coerce")

df = df.dropna()


df["Return"] = df["Close"].pct_change()
df["High_Low_Range"] = df["High"] - df["Low"]



df["EMA20"] = df["Close"].ewm(span=20).mean()
df["EMA50"] = df["Close"].ewm(span=50).mean()
df["Trend"] = (df["EMA20"] > df["EMA50"]).astype(int)

last_row = df.iloc[-1]

print(df.columns)

trend = last_row["Trend"]
structure = 0

new_data = pd.DataFrame({
    "Return": [last_row["Return"]],
    "High_Low_Range": [last_row["High_Low_Range"]],
    "Structure_Encoded": [structure]
})

prediction = model.predict(new_data)

if prediction[0] == 1:
    print("Prediction: UP")
else:
    print("Prediction: DOWN")


#print("Prediction:", "UP" if prediction[0] == 1 else "DOWN")
#print("Date:", df.iloc[-1]["Date"])