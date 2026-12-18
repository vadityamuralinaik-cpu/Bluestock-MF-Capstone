import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*05_category_inflows.csv"))

if not files:
    raise FileNotFoundError("Category inflows dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Clean text columns
df["category"] = df["category"].astype("string").str.strip()

# Convert month
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert numeric column
df["net_inflow_crore"] = pd.to_numeric(
    df["net_inflow_crore"], errors="coerce"
)

# Remove invalid records
df = df.dropna(
    subset=["month", "category", "net_inflow_crore"]
)

# Remove duplicates
df = df.drop_duplicates(
    subset=["month", "category"]
)

# Sort
df = df.sort_values(
    ["month", "category"]
).reset_index(drop=True)

# Format month
df["month"] = df["month"].dt.strftime("%Y-%m")

# Save
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "clean_category_inflows.csv"
df.to_csv(output_file, index=False)

print("\nCATEGORY INFLOWS CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved:", output_file)