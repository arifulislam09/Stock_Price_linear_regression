from pathlib import Path

from flask import Flask, jsonify, request, send_from_directory


FEATURE_ORDER = ["Open", "High", "Low", "Volume", "MA10", "MA50"]
SCALER_MEAN = [
    143.9075171605921,
    144.72752459927494,
    143.1228542768467,
    3025902.6411557985,
    143.76859657342047,
    143.04618873348875,
]
SCALER_SCALE = [
    37.16460817782451,
    37.183715778717286,
    37.191405727876635,
    1168339.4709835553,
    37.1745592337135,
    37.12763024727905,
]
COEFFICIENTS = [
    26.731649547393687,
    0.19751737400754532,
    -0.6803311311407634,
    -0.01029800586627301,
    12.049059044953928,
    -1.1366283818252814,
]
INTERCEPT = 143.93305763114878

app = Flask(__name__)
BASE_DIR = Path(__file__).resolve().parent.parent


@app.get("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/predict")
def predict():
    try:
        body = request.get_json(silent=True)
        if not isinstance(body, dict):
            return jsonify({"error": "Invalid JSON body"}), 400

        values = []
        for feature in FEATURE_ORDER:
            if feature not in body:
                return jsonify({"error": f"Missing field: {feature}"}), 400
            values.append(float(body[feature]))

        scaled = [
            (value - mean) / scale
            for value, mean, scale in zip(values, SCALER_MEAN, SCALER_SCALE)
        ]
        predicted = INTERCEPT + sum(w * x for w, x in zip(COEFFICIENTS, scaled))

        return jsonify(
            {"predicted_close": predicted, "feature_order": FEATURE_ORDER}
        ), 200
    except (TypeError, ValueError):
        return jsonify({"error": "All fields must be numeric"}), 400
    except Exception:
        return jsonify({"error": "Unexpected server error"}), 500
