import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*06_industry_folio_count.csv"))

if not files:
    raise FileNotFoundError("Industry folio dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Convert month
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Numeric columns
numeric_cols = [
    "total_folios_crore",
    "equity_folios_crore",
    "debt_folios_crore",
    "hybrid_folios_crore",
    "others_folios_crore"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=["month"] + numeric_cols
)

# Validate positive values
for col in numeric_cols:
    df = df[df[col] >= 0]

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Sort
df = df.sort_values("month").reset_index(drop=True)

# Format month
df["month"] = df["month"].dt.strftime("%Y-%m")

# Save
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "clean_folio_count.csv"
df.to_csv(output_file, index=False)

print("\nINDUSTRY FOLIO CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved:", output_file)