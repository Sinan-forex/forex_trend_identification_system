import pandas as pd

df = pd.read_csv("data/market_structure_realtime.csv")

df["Next_Close"] = df["Close"].shift(-1)

df["Target"] = (
    df["Next_Close"] > df["Close"]
).astype(int)

print(df[["Date", "Close", "Next_Close", "Target"]].head(10))

df["Return"] = df["Close"].pct_change()

df["High_Low_Range"] = df["High"] - df["Low"]

print(
    df[
        ["Date", "Close", "Return", "High_Low_Range"]
    ].head(10)
)

df = df.dropna()

print(df.head())


from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

features = ["Return", "High_Low_Range","Structure_Encoded"]

X = df[features]
y = df["Target"]

train_size = int(len(X) * 0.8)

X_train = X.iloc[:train_size]
X_test = X.iloc[train_size:]

y_train = y.iloc[:train_size]
y_test = y.iloc[train_size:]
model = RandomForestClassifier(
    n_estimators=500,
    max_depth= 8,
    min_samples_split=20,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

print("Total Rows:", len(df))

print("\nFeature Importance:")
for name, importance in zip(features, model.feature_importances_):
    print(name, ":", importance)


print(df.columns)


import joblib

joblib.dump(model,"model.pkl")
print("model saved !")

