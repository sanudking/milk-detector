# Low-Cost Milk Adulteration Detector (Working Prototype)

This repository contains a runnable prototype of a milk purity/adulteration detection system.

Current capabilities:
- Rule-based detection for common adulteration signatures
- Optional machine learning classifier (Random Forest)
- CSV batch prediction pipeline
- Synthetic data generation for model training

## Target adulterants in this prototype
- Water
- Detergent
- Urea
- Starch
- Mixed adulteration

## Quick Start

1. Create and activate a Python environment (3.10+ recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Generate realistic training data:

```bash
python data/generate_dataset.py --samples-per-class 280
```

Optional: merge your real measured labeled samples to improve real-world behavior:

```bash
python data/generate_dataset.py --samples-per-class 220 --real-data data/real_world_samples.csv --real-weight 4
```

Optional: add demo-boost samples (high-clarity cases) to increase confidence on showcase inputs:

```bash
python data/generate_dataset.py --samples-per-class 1200 --demo-boost-per-class 500 --output data/training_samples_large_demo.csv
python app.py train --dataset data/training_samples_large_demo.csv --model-path models/rf_model.joblib
```

Use the template at `data/real_world_samples_template.csv` and save your collected file as `data/real_world_samples.csv`.

4. Train model:

```bash
python app.py train --dataset data/training_samples.csv --model-path models/rf_model.joblib
```

5. Predict one sample with rules:

```bash
python app.py detect --ph 6.6 --conductivity 3.9 --density 1.019 --turbidity 100 --temperature 25
```

6. Predict one sample with ML model (if trained):

```bash
python app.py detect --ph 7.3 --conductivity 6.9 --density 1.031 --turbidity 205 --temperature 26 --model-path models/rf_model.joblib
```

7. Batch prediction from CSV:

```bash
python app.py batch-detect --input-csv data/example_readings.csv --output-csv data/predictions.csv --model-path models/rf_model.joblib
```

## Website Demo (No ESP Required)

Run the web app:

```bash
python web_app.py
```

Open your browser at:

```text
http://127.0.0.1:5000
```

Demo flow for professor:
- Use preset buttons (Pure, Water Mix, Detergent, Starch) to auto-fill values.
- Switch between Rules and Machine Learning mode.
- Click Run Detection and show confidence bars + explanation flags.
- If ML model file is missing, app auto-falls back to rules with a visible message.

## Input Features
- ph
- conductivity (mS/cm)
- density (g/ml)
- turbidity (NTU)
- temperature (C)
- iodine_reaction (0 or 1)
- milk_type (cow/buffalo/toned)

## Real-World Accuracy Note
- Strong real-world accuracy requires real labeled measurements from your own sensors and milk sources.
- The new generator is more realistic (milk-type aware, temperature effects, concentration effects, sensor noise), but it is still simulated data.
- Best practice: keep adding true field samples to `data/real_world_samples.csv` and retrain periodically.

## Project Structure

- app.py: CLI entry point for detection and training
- src/milk_detector/rules.py: threshold and logic-based classifier
- src/milk_detector/ml.py: training/loading/inference for ML model
- data/generate_dataset.py: synthetic dataset generator
- data/example_readings.csv: sample real-time style input file

## Hardware Bridge (Next Step)
You can send sensor values from ESP32/Arduino over serial/Wi-Fi in the same feature format and feed them into this app.

Recommended next integration:
- ESP32 firmware collects pH, conductivity, density estimate, turbidity, temperature
- Send JSON packet to laptop/mobile app
- Call the same detection logic for result display on OLED/app/dashboard
