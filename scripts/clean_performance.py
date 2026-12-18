import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

files = list(RAW_DIR.glob("*07_scheme_performance.csv"))

if not files:
    raise FileNotFoundError("Scheme performance CSV not found.")

df = pd.read_csv(files[0])

print("Original Shape:", df.shape)

# Convert numeric columns
for column in df.columns:
    if any(word in column.lower() for word in
           ["return", "expense_ratio", "alpha", "beta", "sharpe", "std_dev"]):
        df[column] = pd.to_numeric(df[column], errors="coerce")

# Check expense ratio
expense_column = "expense_ratio_pct"

if expense_column in df.columns:
    df["expense_ratio_flag"] = ~df[expense_column].between(0.1, 2.5)
    print("\nExpense Ratio Anomalies:")
    print(df["expense_ratio_flag"].value_counts())
else:
    print("\nExpense ratio column not found.")

# Identify missing numeric values
print("\nMissing Numeric Values:")
print(df.select_dtypes(include="number").isnull().sum())

# Save cleaned dataset
output_file = PROCESSED_DIR / "clean_performance.csv"

df.to_csv(output_file, index=False)

print("\nSCHEME PERFORMANCE CLEANING COMPLETED")
print("Cleaned Shape:", df.shape)
print("Saved:", output_file)