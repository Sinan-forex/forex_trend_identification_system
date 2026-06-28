import pandas as pd
import joblib
from sklearn.metrics import accuracy_score

# Load model
model = joblib.load("models/model.pkl")

# Load data
data = pd.read_csv("data/market_structure_realtime.csv")

# Features
X = data[[
    "Return",
    "High_Low_Range",
    "Structure_Encoded"
]]

# Actual target
y = data["Target"]

# Prediction
predictions = model.predict(X)

# Accuracy
accuracy = accuracy_score(y, predictions)
print("Backtest Accuracy:", accuracy)

# Add predictions to dataframe
data["Prediction"] = predictions

print(
    data[
        ["Date", "Close", "Target", "Prediction"]
    ].tail(20)
)