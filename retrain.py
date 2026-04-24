"""Quick script to retrain the ML model with corrected dataset."""
from src.milk_detector.ml import train_model

if __name__ == "__main__":
    summary = train_model("data/training_samples.csv", "models/rf_model.joblib")
    print(f"\nModel saved to: {summary.model_path}")
    print(f"Test samples: {summary.test_samples}")
    print(f"\nClassification Report:")
    for label, metrics in summary.report.items():
        if isinstance(metrics, dict) and "f1-score" in metrics:
            print(f"  {label:25s}  precision={metrics['precision']:.3f}  recall={metrics['recall']:.3f}  f1={metrics['f1-score']:.3f}")
    
    # Print overall accuracy
    if "accuracy" in summary.report:
        print(f"\n  Overall Accuracy: {summary.report['accuracy']:.3f}")
    if "macro avg" in summary.report:
        m = summary.report["macro avg"]
        print(f"  Macro F1: {m['f1-score']:.3f}")
