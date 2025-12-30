from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route("/")
def home():
    return jsonify({"status": "API running"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    hr = data["heart_rate"]
    spo2 = data["spo2"]
    activity = data["activity"]

    pred = model.predict([[hr, spo2, activity]])[0]

    risk = {0: "Normal", 1: "Warning", 2: "Critical"}

    return jsonify({"risk_level": risk[pred]})

if __name__ == "__main__":
    app.run(debug=True)
