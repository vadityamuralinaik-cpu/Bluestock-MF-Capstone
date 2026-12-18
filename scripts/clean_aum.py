import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Find original AUM CSV
files = list(RAW_DIR.glob("*03_aum_by_fund_house.csv"))

if not files:
    raise FileNotFoundError("AUM dataset not found in data/raw")

input_file = files[0]
output_file = PROCESSED_DIR / "clean_aum.csv"

# Load dataset
df = pd.read_csv(input_file)

print("Original Shape:", df.shape)

# Clean column text
df["fund_house"] = df["fund_house"].astype("string").str.strip()

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Convert numeric columns
numeric_cols = [
    "aum_lakh_crore",
    "aum_crore",
    "num_schemes"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=["date", "fund_house"] + numeric_cols
)

# Validate positive AUM and scheme count
df = df[
    (df["aum_lakh_crore"] > 0) &
    (df["aum_crore"] > 0) &
    (df["num_schemes"] > 0)
]

# Remove duplicates
df = df.drop_duplicates(
    subset=["date", "fund_house"]
)

# Sort records
df = df.sort_values(
    by=["fund_house", "date"]
).reset_index(drop=True)

# Save cleaned dataset
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("\nAUM CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved:", output_file)