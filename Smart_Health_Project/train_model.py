import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

df = pd.read_csv("health_data.csv")

X = df[["heart_rate", "spo2", "activity"]]
y = df["risk"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained successfully")
