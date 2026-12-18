import pandas as pd
from pathlib import Path
import re

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

# Identify manager-provided CSV files
csv_files = [
    file for file in RAW_DIR.glob("*.csv")
    if re.search(r"-\d{2}_", file.name)
]

print("=" * 60)
print("BLUESTOCK MUTUAL FUND DATASET VERIFICATION")
print("=" * 60)

print(f"\nTotal manager datasets found: {len(csv_files)}")

for file in sorted(csv_files):

    print("\n" + "=" * 60)
    print("Dataset:", file.name)

    df = pd.read_csv(file)

    print("\nShape:", df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

print("\nDataset verification completed.")