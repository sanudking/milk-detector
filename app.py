from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from src.milk_detector import (
    SensorReading,
    detect_with_rules,
    load_model,
    predict_with_model,
    train_model,
)


def _to_reading(args: argparse.Namespace) -> SensorReading:
    return SensorReading(
        ph=args.ph,
        conductivity=args.conductivity,
        density=args.density,
        turbidity=args.turbidity,
        temperature=args.temperature,
        iodine_reaction=args.iodine_reaction,
        milk_type=args.milk_type,
    )


def cmd_detect(args: argparse.Namespace) -> None:
    reading = _to_reading(args)

    if args.model_path and Path(args.model_path).exists():
        model = load_model(args.model_path)
        label, confidence, score_map = predict_with_model(model, reading)
        output = {
            "mode": "ml",
            "prediction": label,
            "confidence": round(confidence, 3),
            "scores": {k: round(v, 3) for k, v in score_map.items()},
        }
    else:
        result = detect_with_rules(reading)
        output = {
            "mode": "rules",
            "prediction": result.predicted_label,
            "confidence": result.confidence,
            "scores": result.scores,
            "flags": result.flags,
        }

    print(json.dumps(output, indent=2))


def cmd_train(args: argparse.Namespace) -> None:
    summary = train_model(args.dataset, args.model_path)
    macro_f1 = summary.report.get("macro avg", {}).get("f1-score", 0.0)

    print("Training complete")
    print(f"Model saved to: {summary.model_path}")
    print(f"Test samples: {summary.test_samples}")
    print(f"Macro F1: {macro_f1:.3f}")


def cmd_batch_detect(args: argparse.Namespace) -> None:
    df = pd.read_csv(args.input_csv)
    required = {"ph", "conductivity", "density", "turbidity", "temperature", "iodine_reaction"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns in input CSV: {sorted(missing)}")

    results = []

    model = None
    if args.model_path and Path(args.model_path).exists():
        model = load_model(args.model_path)

    for _, row in df.iterrows():
        reading = SensorReading(
            ph=float(row["ph"]),
            conductivity=float(row["conductivity"]),
            density=float(row["density"]),
            turbidity=float(row["turbidity"]),
            temperature=float(row["temperature"]),
            iodine_reaction=bool(row["iodine_reaction"]),
            milk_type=str(row.get("milk_type", "cow")),
        )

        if model:
            pred, conf, _ = predict_with_model(model, reading)
            results.append({"prediction": pred, "confidence": round(conf, 3)})
        else:
            res = detect_with_rules(reading)
            results.append({"prediction": res.predicted_label, "confidence": res.confidence})

    out_df = df.copy()
    out_df["prediction"] = [item["prediction"] for item in results]
    out_df["confidence"] = [item["confidence"] for item in results]

    output_path = args.output_csv or "data/predictions.csv"
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    out_df.to_csv(output_path, index=False)

    print(f"Processed {len(out_df)} samples")
    print(f"Predictions saved to: {output_path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Milk adulteration detection prototype")
    subparsers = parser.add_subparsers(required=True)

    detect = subparsers.add_parser("detect", help="Run a single-sample prediction")
    detect.add_argument("--ph", type=float, required=True)
    detect.add_argument("--conductivity", type=float, required=True)
    detect.add_argument("--density", type=float, required=True)
    detect.add_argument("--turbidity", type=float, required=True)
    detect.add_argument("--temperature", type=float, required=True)
    detect.add_argument("--iodine-reaction", action="store_true")
    detect.add_argument("--milk-type", default="cow", choices=["cow", "buffalo", "toned"])
    detect.add_argument("--model-path", default="models/rf_model.joblib")
    detect.set_defaults(func=cmd_detect)

    train = subparsers.add_parser("train", help="Train an ML model from dataset")
    train.add_argument("--dataset", default="data/training_samples.csv")
    train.add_argument("--model-path", default="models/rf_model.joblib")
    train.set_defaults(func=cmd_train)

    batch = subparsers.add_parser("batch-detect", help="Predict all samples from a CSV file")
    batch.add_argument("--input-csv", default="data/example_readings.csv")
    batch.add_argument("--output-csv", default="data/predictions.csv")
    batch.add_argument("--model-path", default="models/rf_model.joblib")
    batch.set_defaults(func=cmd_batch_detect)

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
