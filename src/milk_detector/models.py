from dataclasses import dataclass
from typing import Dict, List


@dataclass
class SensorReading:
    ph: float
    conductivity: float  # mS/cm
    density: float  # g/ml
    turbidity: float  # NTU
    temperature: float  # celsius
    iodine_reaction: bool = False
    milk_type: str = "cow"


@dataclass
class DetectionResult:
    predicted_label: str
    confidence: float
    scores: Dict[str, float]
    flags: List[str]
