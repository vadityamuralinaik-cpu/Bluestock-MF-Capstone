import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*10_benchmark_indices.csv"))

if not files:
    raise FileNotFoundError("Benchmark dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Clean index names
df["index_name"] = df["index_name"].astype("string").str.strip()

# Convert date
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

# Convert closing value
df["close_value"] = pd.to_numeric(
    df["close_value"], errors="coerce"
)

# Remove invalid records
df = df.dropna(
    subset=["date", "index_name", "close_value"]
)

# Validate closing value
df = df[df["close_value"] > 0]

# Remove duplicate index-date records
df = df.drop_duplicates(
    subset=["date", "index_name"]
)

# Sort
df = df.sort_values(
    ["index_name", "date"]
).reset_index(drop=True)

# Save
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "clean_benchmark_indices.csv"
df.to_csv(output_file, index=False)

print("\nBENCHMARK INDICES CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Index Names:", df["index_name"].unique())
print("Saved:", output_file)