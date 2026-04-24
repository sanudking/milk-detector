import json
import logging
import re
from src.milk_detector.models import SensorReading
from src.milk_detector.rules import detect_with_rules

def extract_presets():
    with open('templates/index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    match = re.search(r'const presets = (\{.*?\});\n\n\s*const blindSamples', html, re.DOTALL)
    if not match:
        raise ValueError("Could not find presets json")

    presets_js = match.group(1)
    
    # We must convert the JS object to valid JSON by quoting keys
    presets_json_str = re.sub(r'([a-zA-Z_0-9]+):\s*([\[\{\d\.\w\s",\-]+)', r'"\1": \2', presets_js)
    # Fix unquoted true/false
    presets_json_str = re.sub(r':\s*true(\s*[,}])', r': true\1', presets_json_str)
    presets_json_str = re.sub(r':\s*false(\s*[,}])', r': false\1', presets_json_str)
    
    # Simple eval hack for JS dictionary in Python
    # It's safe since we know it's just our html file
    presets_dict = {}
    
    # Let's just use regex to parse out each sample array
    for category in ['pure', 'water', 'detergent', 'starch', 'urea', 'mixed']:
        cat_match = re.search(f'"{category}": \[((?:.*?))\]', presets_json_str, re.DOTALL)
        if cat_match:
            samples_str = cat_match.group(1)
            # Find all objects
            obj_matches = re.finditer(r'\{([^\}]+)\}', samples_str)
            samples = []
            for obj in obj_matches:
                obj_str = obj.group(1)
                sample = {}
                for kv in obj_str.split(","):
                    k, v = kv.split(":", 1)
                    k = k.strip().strip('"')
                    v = v.strip().strip('"')
                    if v == 'true': v = True
                    elif v == 'false': v = False
                    else:
                        try: v = float(v)
                        except: pass
                    sample[k] = v
                samples.append(sample)
            presets_dict[category] = samples
    
    return presets_dict

def test_samples():
    presets = extract_presets()
    all_correct = True
    for category, samples in presets.items():
        print(f"\\n[{category.upper()}]")
        for i, sample in enumerate(samples):
            reading = SensorReading(
                ph=sample['ph'],
                conductivity=sample['conductivity'],
                density=sample['density'],
                turbidity=sample['turbidity'],
                temperature=sample['temperature'],
                iodine_reaction=sample['iodine_reaction'],
                milk_type=sample['milk_type'],
            )
            res = detect_with_rules(reading)
            target = category
            if category == 'mixed':
                target = 'mixed_adulteration'
            
            is_correct = res.predicted_label == target
            if not is_correct:
                all_correct = False
                print(f"❌ Sample {i+1}: expected {target}, got {res.predicted_label} (conf: {res.confidence})")
                print(f"   Scores: {res.scores}")
                print(f"   Flags: {res.flags}")
            else:
                print(f"✅ Sample {i+1}: correct (conf: {res.confidence})")

    if all_correct:
        print("\\nALL SAMPLES CORRECT!")
    else:
        print("\\nSOME SAMPLES FAILED!")

if __name__ == "__main__":
    test_samples()
