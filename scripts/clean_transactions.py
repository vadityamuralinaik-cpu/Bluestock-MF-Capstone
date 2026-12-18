import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Find manager-provided file
files = list(RAW_DIR.glob("*08_investor_transactions.csv"))

if not files:
    raise FileNotFoundError("Investor transactions CSV not found.")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .astype(str)
    .str.strip()
    .str.lower()
    .replace({
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "lump sum": "Lumpsum",
        "redemption": "Redemption"
    })
)

# Fix transaction dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# Validate transaction amounts
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

df = df.dropna(
    subset=["transaction_date", "amount_inr"]
)

df = df[df["amount_inr"] > 0]

# Validate transaction types
valid_types = ["SIP", "Lumpsum", "Redemption"]

df = df[df["transaction_type"].isin(valid_types)]

# Standardize KYC status
df["kyc_status"] = (
    df["kyc_status"].astype(str).str.strip().str.title()
)

valid_kyc = ["Verified", "Pending"]

df = df[df["kyc_status"].isin(valid_kyc)]

# Remove duplicate transactions
df = df.drop_duplicates()

# Save cleaned data
output_file = PROCESSED_DIR / "clean_transactions.csv"

df.to_csv(output_file, index=False)

print("\nTRANSACTION CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("\nTransaction Types:")
print(df["transaction_type"].value_counts())

print("\nKYC Status:")
print(df["kyc_status"].value_counts())

print("\nMissing Values:")
print(df.isnull().sum())

print("\nSaved:", output_file)