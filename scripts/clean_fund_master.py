import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/raw/1788499983024-b042c300-01_fund_master.csv")
output_file = Path("data/processed/clean_fund_master.csv")

# Load original dataset
df = pd.read_csv(input_file)

print("ORIGINAL SHAPE:", df.shape)

# Remove duplicate records
df = df.drop_duplicates(subset=["amfi_code"])

# Clean text columns
text_columns = [
    "fund_house",
    "scheme_name",
    "category",
    "sub_category",
    "plan",
    "benchmark",
    "fund_manager",
    "risk_category",
    "sebi_category_code"
]

for col in text_columns:
    df[col] = df[col].astype("string").str.strip()

# Convert data types
df["amfi_code"] = pd.to_numeric(df["amfi_code"], errors="coerce")
df["launch_date"] = pd.to_datetime(df["launch_date"], errors="coerce")

numeric_columns = [
    "expense_ratio_pct",
    "exit_load_pct",
    "min_sip_amount",
    "min_lumpsum_amount"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Validate AMFI code
df = df.dropna(subset=["amfi_code"])
df["amfi_code"] = df["amfi_code"].astype(int)

# Sort records
df = df.sort_values("amfi_code")

# Save cleaned dataset
df.to_csv(output_file, index=False)

print("\nFUND MASTER CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Rows:", df.duplicated().sum())
print("\nSaved:", output_file)