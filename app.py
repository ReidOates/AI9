from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

FEATURE_NAMES = [
    "Area",
    "MajorAxisLength",
    "MinorAxisLength",
    "Eccentricity",
    "ConvexArea",
    "EquivDiameter",
    "Extent",
    "Perimeter",
    "Roundness",
    "AspectRation",
]

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        values = []
        for name in FEATURE_NAMES:
            raw_value = request.form.get(name)
            if raw_value is None or raw_value.strip() == "":
                raise ValueError(f"Field {name} is required")
            values.append(float(raw_value))

        data = pd.DataFrame([values], columns=FEATURE_NAMES)
        data = scaler.transform(data)

        prediction = model.predict(data)[0]
        prob = model.predict_proba(data)
        confidence = round(float(np.max(prob[0])) * 100, 2)

        result = "Jasmine" if prediction == 1 else "Gonen"

    except ValueError as error:
        result = f"Input tidak valid: {error}"
        confidence = None
    except Exception as error:
        result = "Terjadi kesalahan pada prediksi. Coba lagi."
        confidence = None
        app.logger.error("Predict error: %s", error)

    return render_template(
        "index.html",
        prediction_text=result,
        confidence=confidence,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
