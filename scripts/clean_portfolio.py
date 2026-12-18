import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*09_portfolio_holdings.csv"))

if not files:
    raise FileNotFoundError("Portfolio holdings dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Clean text columns
text_cols = [
    "stock_symbol",
    "stock_name",
    "sector"
]

for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

# Convert date
df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

# Convert numeric columns
numeric_cols = [
    "amfi_code",
    "weight_pct",
    "market_value_cr",
    "current_price_inr"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid records
df = df.dropna(
    subset=[
        "amfi_code",
        "stock_symbol",
        "stock_name",
        "sector",
        "weight_pct",
        "market_value_cr",
        "current_price_inr",
        "portfolio_date"
    ]
)

# Validate values
df = df[
    (df["weight_pct"] >= 0) &
    (df["weight_pct"] <= 100) &
    (df["market_value_cr"] >= 0) &
    (df["current_price_inr"] > 0)
]

# Remove duplicates
df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
)

# Sort records
df = df.sort_values(
    ["amfi_code", "portfolio_date", "stock_symbol"]
).reset_index(drop=True)

# Save
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "clean_portfolio_holdings.csv"
df.to_csv(output_file, index=False)

print("\nPORTFOLIO HOLDINGS CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved:", output_file)