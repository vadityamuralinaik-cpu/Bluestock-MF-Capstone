
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load raw data
df = pd.read_csv(RAW_DIR / "fund_master.csv")

# Remove duplicate records
df = df.drop_duplicates(subset=["schemeCode"])

# Clean text columns
df["schemeName"] = df["schemeName"].astype(str).str.strip()

# Standardize missing ISIN values
for col in ["isinGrowth", "isinDivReinvestment"]:
    df[col] = df[col].fillna("Not Available")

# Save cleaned data
df.to_csv(
    PROCESSED_DIR / "fund_master_cleaned.csv",
    index=False
)

print("Data cleaning completed!")
print("Final shape:", df.shape)
print("Saved to data/processed/")
