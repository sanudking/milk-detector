"""Milk adulteration detection prototype package."""

from .models import SensorReading, DetectionResult
from .rules import detect_with_rules
from .ml import train_model, predict_with_model, load_model, train_real_model, predict_real_model

__all__ = [
    "SensorReading",
    "DetectionResult",
    "detect_with_rules",
    "train_model",
    "predict_with_model",
    "load_model",
    "train_real_model",
    "predict_real_model",
]
