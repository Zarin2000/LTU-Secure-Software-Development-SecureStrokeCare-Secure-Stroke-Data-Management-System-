import pandas as pd
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
csv_path = BASE_DIR / "healthcare-dataset-stroke-data.csv"

df = pd.read_csv(csv_path)

# Clean & normalise
df['bmi'] = pd.to_numeric(df['bmi'], errors='coerce')
median_bmi = df['bmi'].median()
df['bmi'] = df['bmi'].fillna(median_bmi)

binary_fields = ['hypertension', 'heart_disease', 'stroke']
for col in binary_fields:
    df[col] = df[col].astype(int)

df['age'] = pd.to_numeric(df['age'], errors='coerce')
df['avg_glucose_level'] = pd.to_numeric(df['avg_glucose_level'], errors='coerce')

records = df.to_dict(orient='records')

out_path = BASE_DIR / "clean_stroke_records.json"
with out_path.open("w") as f:
    json.dump(records, f, indent=4)

print(f"Saved {len(records)} cleaned records to {out_path}")
