import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

files = list(RAW_DIR.glob("*04_monthly_sip_inflows.csv"))

if not files:
    raise FileNotFoundError("Monthly SIP dataset not found")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Clean month column
df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

# Convert numeric columns
numeric_cols = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore",
    "yoy_growth_pct"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove invalid months
df = df.dropna(subset=["month"])

# Remove duplicate months
df = df.drop_duplicates(subset=["month"])

# Validate positive financial values
positive_cols = [
    "sip_inflow_crore",
    "active_sip_accounts_crore",
    "new_sip_accounts_lakh",
    "sip_aum_lakh_crore"
]

for col in positive_cols:
    df = df[df[col].isna() | (df[col] > 0)]

# Sort by month
df = df.sort_values("month").reset_index(drop=True)

# Restore YYYY-MM format
df["month"] = df["month"].dt.strftime("%Y-%m")

# Save
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

output_file = PROCESSED_DIR / "clean_monthly_sip.csv"
df.to_csv(output_file, index=False)

print("\nMONTHLY SIP CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Missing Values:\n", df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
print("Saved:", output_file)