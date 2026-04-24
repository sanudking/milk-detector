from __future__ import annotations

import argparse
import random
from pathlib import Path
from typing import Any, Dict

import pandas as pd

RANDOM_SEED = 42

# Baselines per milk type (mean values at 25°C)
BASELINES: Dict[str, Dict[str, float]] = {
    "cow":     {"ph": 6.68, "conductivity": 5.0,  "density": 1.0305, "turbidity": 185.0},
    "buffalo": {"ph": 6.62, "conductivity": 5.4,  "density": 1.0335, "turbidity": 225.0},
    "toned":   {"ph": 6.72, "conductivity": 4.8,  "density": 1.0275, "turbidity": 155.0},
}

# Natural per-class variability (1-sigma) — kept tight so adulteration signal is visible
NATURAL_SIGMA: Dict[str, float] = {
    "ph":          0.06,
    "conductivity": 0.15,
    "density":     0.0010,
    "turbidity":   10.0,
    "temperature": 0.35,
}

# ── adulteration concentration ranges (fraction) ──────────────────────────────
# Wider / stronger ranges so the signal clearly separates from pure milk.
CONC_RANGES = {
    "water":              (0.20, 0.45),   # was 0.12–0.35
    "detergent":          (0.12, 0.30),   # was 0.08–0.24
    "urea":               (0.12, 0.30),   # was 0.07–0.24
    "starch":             (0.15, 0.40),   # was 0.09–0.30
    # mixed: water always present + one strong secondary adulterant
    "mixed_water":        (0.15, 0.30),
    "mixed_secondary":    (0.10, 0.22),
}


def _clip(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def _milk_type() -> str:
    return random.choices(["cow", "buffalo", "toned"], weights=[0.55, 0.25, 0.20], k=1)[0]


def _base_sample(milk_type: str) -> Dict[str, Any]:
    """Generate a clean baseline reading with temperature compensation and ONE noise pass."""
    base = BASELINES[milk_type]
    temperature = random.uniform(18.0, 35.0)

    # Thermal compensation (same physics as ml.py)
    conductivity = base["conductivity"] * (1 + 0.018 * (temperature - 25.0))
    density      = base["density"]      * (1 - 0.00022 * (temperature - 25.0))

    return {
        "ph":          random.gauss(base["ph"],          NATURAL_SIGMA["ph"]),
        "conductivity": random.gauss(conductivity,        NATURAL_SIGMA["conductivity"]),
        "density":     random.gauss(density,              NATURAL_SIGMA["density"]),
        "turbidity":   random.gauss(base["turbidity"],    NATURAL_SIGMA["turbidity"]),
        "temperature": random.gauss(temperature,          NATURAL_SIGMA["temperature"]),
        "iodine_reaction": 0,
    }


# ── adulteration effect functions ─────────────────────────────────────────────

def _with_water(row: Dict[str, Any], c: float) -> None:
    """Water lowers density, conductivity, turbidity, and pH slightly."""
    row["density"]      -= 0.015 * c        # stronger than before (was 0.010)
    row["conductivity"] -= 1.8  * c         # stronger (was 1.4)
    row["turbidity"]    -= 130.0 * c        # stronger (was 110)
    row["ph"]           -= 0.06  * c


def _with_detergent(row: Dict[str, Any], c: float) -> None:
    """Detergent raises pH and conductivity markedly."""
    row["ph"]           += 1.8  * c         # stronger (was 1.5)
    row["conductivity"] += 4.2  * c         # stronger (was 3.8)
    row["turbidity"]    += 120.0 * c        # stronger (was 100)


def _with_urea(row: Dict[str, Any], c: float) -> None:
    """Urea raises pH and density; DECREASES conductivity (aggregates hinder ions)."""
    row["ph"]           += 0.90  * c        # moderate alkaline shift from NH₃ hydrolysis
    row["conductivity"] -= 1.8   * c        # DECREASE — urea aggregates block ion transport
    row["density"]      += 0.004  * c       # noticeable increase (urea added to mask water)
    row["turbidity"]    += 15.0  * c        # very slight — urea is mostly transparent


def _with_starch(row: Dict[str, Any], c: float) -> None:
    """Starch raises density and turbidity dramatically and triggers iodine."""
    row["density"]      += 0.008  * c       # stronger (was 0.006)
    row["turbidity"]    += 300.0  * c       # stronger (was 260)
    row["conductivity"] += 0.9    * c
    # Iodine reaction: near-certain at realistic concentrations
    row["iodine_reaction"] = 1 if random.random() < (0.75 + 0.22 * c) else 0


# ── row finalisation ──────────────────────────────────────────────────────────

def _finalize_row(row: Dict[str, Any], label: str, milk_type: str) -> Dict[str, Any]:
    """Clip to physical bounds — NO extra noise pass (noise was applied once in _base_sample)."""
    row["ph"]           = round(_clip(row["ph"],           5.5, 8.5),  3)
    row["conductivity"] = round(_clip(row["conductivity"], 2.0, 10.5), 3)
    row["density"]      = round(_clip(row["density"],      1.008, 1.048), 4)
    row["turbidity"]    = round(_clip(row["turbidity"],    60.0, 440.0), 2)
    row["temperature"]  = round(_clip(row["temperature"],  10.0, 45.0),  2)
    row["iodine_reaction"] = int(bool(row["iodine_reaction"]))
    row["label"]        = label
    row["milk_type"]    = milk_type
    return row


def _generate_one(label: str) -> Dict[str, Any]:
    milk_type = _milk_type()
    row = _base_sample(milk_type)

    if label == "water":
        _with_water(row, random.uniform(*CONC_RANGES["water"]))

    elif label == "detergent":
        _with_detergent(row, random.uniform(*CONC_RANGES["detergent"]))

    elif label == "urea":
        _with_urea(row, random.uniform(*CONC_RANGES["urea"]))

    elif label == "starch":
        _with_starch(row, random.uniform(*CONC_RANGES["starch"]))

    elif label == "mixed_adulteration":
        # Always: water dilution + one clearly distinguishable secondary adulterant
        _with_water(row, random.uniform(*CONC_RANGES["mixed_water"]))
        secondary = random.choice([_with_detergent, _with_urea, _with_starch])
        secondary(row, random.uniform(*CONC_RANGES["mixed_secondary"]))

    elif label == "pure":
        pass  # natural variation only

    else:
        raise ValueError(f"Unknown label: {label}")

    return _finalize_row(row, label, milk_type)


# ── real-data loader (kept for backward compatibility) ────────────────────────

def _load_real_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {"ph", "conductivity", "density", "turbidity", "temperature", "iodine_reaction", "label"}
    missing = required - set(df.columns)
    if missing:
        raise ValueError(f"Real dataset missing required columns: {sorted(missing)}")
    if "milk_type" not in df.columns:
        df["milk_type"] = "cow"
    df = df.copy()
    df["iodine_reaction"] = df["iodine_reaction"].astype(int)
    df["label"]           = df["label"].astype(str)
    df["milk_type"]       = df["milk_type"].astype(str)
    return df


# ── dataset builder ───────────────────────────────────────────────────────────

def build_dataset(
    samples_per_class: int,
    real_data_path: Path | None,
    real_weight: int,
) -> pd.DataFrame:
    labels = ["pure", "water", "detergent", "urea", "starch", "mixed_adulteration"]
    rows = []
    for label in labels:
        for _ in range(samples_per_class):
            rows.append(_generate_one(label))

    frames = [pd.DataFrame(rows)]

    if real_data_path:
        real_df = _load_real_data(real_data_path)
        frames.append(pd.concat([real_df] * max(1, real_weight), ignore_index=True))

    combined = pd.concat(frames, ignore_index=True)
    return combined.sample(frac=1.0, random_state=RANDOM_SEED).reset_index(drop=True)


# ── CLI ───────────────────────────────────────────────────────────────────────

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate milk adulteration training dataset")
    parser.add_argument("--samples-per-class", type=int, default=1000)
    parser.add_argument("--output",            default="data/training_samples.csv")
    parser.add_argument("--real-data",         default="")
    parser.add_argument("--real-weight",       type=int, default=3)
    parser.add_argument("--seed",              type=int, default=RANDOM_SEED)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    random.seed(args.seed)

    real_path = Path(args.real_data) if args.real_data else None
    df = build_dataset(args.samples_per_class, real_path, args.real_weight)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output, index=False)

    source = f"synthetic (improved, {args.samples_per_class}/class)"
    if real_path:
        source += f" + real({real_path})"
    print(f"Wrote {len(df)} rows ({len(df)//6} per class) to {output} [{source}]")


if __name__ == "__main__":
    main()
