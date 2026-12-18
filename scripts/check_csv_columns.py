import pandas as pd
from pathlib import Path

folder = Path("data/processed")

print("=" * 65)
print("BLUESTOCK - CLEANED CSV COLUMN VERIFICATION")
print("=" * 65)

for file in sorted(folder.glob("*.csv")):

    df = pd.read_csv(file, nrows=5)

    print(f"\nFILE: {file.name}")
    print("COLUMNS:", df.columns.tolist())
    print("TOTAL COLUMNS:", len(df.columns))

print("\n" + "=" * 65)
print("COLUMN VERIFICATION COMPLETED")
print("=" * 65)