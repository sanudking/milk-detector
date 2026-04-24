from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

from flask import Flask, jsonify, render_template, request

from src.milk_detector import SensorReading, detect_with_rules, load_model, predict_with_model, predict_real_model

app = Flask(__name__)


def _to_float(name: str, default: float) -> float:
    raw = request.form.get(name, str(default)).strip()
    try:
        return float(raw)
    except ValueError:
        return default


def _reading_from_form() -> SensorReading:
    return SensorReading(
        ph=_to_float("ph", 6.7),
        conductivity=_to_float("conductivity", 5.0),
        density=_to_float("density", 1.03),
        turbidity=_to_float("turbidity", 180.0),
        temperature=_to_float("temperature", 25.0),
        iodine_reaction=request.form.get("iodine_reaction") == "on",
        milk_type=request.form.get("milk_type", "cow").strip().lower() or "cow",
    )


def _run_prediction(reading: SensorReading, mode: str) -> Dict[str, Any]:
    if mode == "ml":
        model_path = Path("models/rf_model.joblib")
        if model_path.exists():
            model = load_model(str(model_path))
            label, confidence, score_map = predict_with_model(model, reading)
            return {
                "mode": "ml",
                "prediction": label,
                "confidence": round(confidence, 3),
                "scores": {k: round(v, 3) for k, v in score_map.items()},
                "flags": ["ML model inference completed"],
            }

        fallback = detect_with_rules(reading)
        return {
            "mode": "rules",
            "prediction": fallback.predicted_label,
            "confidence": fallback.confidence,
            "scores": fallback.scores,
            "flags": ["Model file not found. Using rule-based detector."] + fallback.flags,
        }

    result = detect_with_rules(reading)
    return {
        "mode": "rules",
        "prediction": result.predicted_label,
        "confidence": result.confidence,
        "scores": result.scores,
        "flags": result.flags,
    }


@app.route("/", methods=["GET", "POST"])
def index() -> str:
    result: Dict[str, Any] | None = None
    mode = "rules"
    form_values = {
        "ph": 6.7,
        "conductivity": 5.0,
        "density": 1.03,
        "turbidity": 180.0,
        "temperature": 25.0,
        "iodine_reaction": False,
        "milk_type": "cow",
        "selected_blind_code": "",
    }

    if request.method == "POST":
        mode = request.form.get("mode", "rules")
        reading = _reading_from_form()
        form_values = {
            "ph": reading.ph,
            "conductivity": reading.conductivity,
            "density": reading.density,
            "turbidity": reading.turbidity,
            "temperature": reading.temperature,
            "iodine_reaction": reading.iodine_reaction,
            "milk_type": reading.milk_type,
            "selected_blind_code": request.form.get("selected_blind_code", ""),
        }
        result = _run_prediction(reading, mode)

    return render_template("index.html", result=result, form_values=form_values, mode=mode)


@app.route("/api/predict", methods=["POST"])
def api_predict() -> Any:
    data = request.get_json(silent=True) or {}

    reading = SensorReading(
        ph=float(data.get("ph", 6.7)),
        conductivity=float(data.get("conductivity", 5.0)),
        density=float(data.get("density", 1.03)),
        turbidity=float(data.get("turbidity", 180.0)),
        temperature=float(data.get("temperature", 25.0)),
        iodine_reaction=bool(data.get("iodine_reaction", False)),
        milk_type=str(data.get("milk_type", "cow")).lower(),
    )
    mode = str(data.get("mode", "rules"))

    return jsonify(_run_prediction(reading, mode))


if __name__ == "__main__":
    app.run(debug=True, port=5001)

@app.route("/real-data", methods=["GET", "POST"])
def real_data() -> str:
    result: Dict[str, Any] | None = None
    form_values = {
        "pH": 6.6,
        "Temprature": 35.0,
        "Taste": 1,
        "Odor": 0,
        "Fat": 1,
        "Turbidity": 0,
        "Colour": 254,
    }

    if request.method == "POST":
        form_values = {
            "pH": _to_float("ph", 6.6),
            "Temprature": _to_float("temperature", 35.0),
            "Taste": 1 if request.form.get("taste") == "on" else 0,
            "Odor": 1 if request.form.get("odor") == "on" else 0,
            "Fat": 1 if request.form.get("fat") == "on" else 0,
            "Turbidity": 1 if request.form.get("turbidity") == "on" else 0,
            "Colour": _to_float("colour", 254),
        }
        
        reading = {
            "pH": form_values["pH"],
            "Temprature": form_values["Temprature"],
            "Taste": form_values["Taste"],
            "Odor": form_values["Odor"],
            "Fat ": form_values["Fat"],
            "Turbidity": form_values["Turbidity"],
            "Colour": form_values["Colour"],
        }

        model_path = Path("models/rf_model_real.joblib")
        if model_path.exists():
            model = load_model(str(model_path))
            label, confidence, score_map = predict_real_model(model, reading)
            result = {
                "mode": "real-ml",
                "prediction": label,
                "confidence": round(confidence, 3),
                "scores": {k: round(v, 3) for k, v in score_map.items()},
                "flags": ["Inference on Real Milk Quality dataset completed", f"Colour value: {form_values['Colour']}"],
            }
        else:
            result = {
                 "mode": "error",
                 "prediction": "Model Not Found",
                 "confidence": 0,
                 "scores": {},
                 "flags": ["models/rf_model_real.joblib not found. Train it first."]
            }
            
    return render_template("real_data_test.html", result=result, form_values=form_values)
