from flask import Flask, request, jsonify
import joblib
import pandas as pd
from datetime import datetime
import os

app = Flask(__name__)

# ---- 1. Load the trained model pipeline ----
MODEL_PATH = os.path.join("..", "ml_pipeline", "model.xgb")
print(f"Loading model from: {MODEL_PATH}")
model = joblib.load(MODEL_PATH)
print("Model loaded successfully.")

@app.route("/health", methods=["GET"])
def health_check():
    return jsonify({"status": "ok"}), 200

@app.route("/predict", methods=["POST"])
def predict():
    """
    Expects JSON like:
    {
      "age": 39,
      "workclass": "State-gov",
      "fnlwgt": 77516,
      "education": "Bachelors",
      "educational-num": 13,
      "marital-status": "Never-married",
      "occupation": "Adm-clerical",
      "relationship": "Not-in-family",
      "race": "White",
      "gender": "Male",
      "capital-gain": 2174,
      "capital-loss": 0,
      "hours-per-week": 40,
      "native-country": "United-States"
    }
    """
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No JSON body sent"}), 400

        # Create DataFrame with a single row
        df = pd.DataFrame([data])

        # Get prediction and probability
        pred = int(model.predict(df)[0])           # 0 or 1
        proba = float(model.predict_proba(df)[0][1])  # P(high income)

        result = {
            "prediction": pred,
            "probability_high_income": proba,
            "timestamp": datetime.utcnow().isoformat() + "Z"
        }

        return jsonify(result), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
