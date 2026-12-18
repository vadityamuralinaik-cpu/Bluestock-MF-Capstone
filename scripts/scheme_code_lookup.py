import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")

# Find manager-provided fund master CSV
files = list(RAW_DIR.glob("*01_fund_master.csv"))

if not files:
    print("Fund master CSV file not found!")
    print("Available CSV files:")
    for file in RAW_DIR.glob("*.csv"):
        print(file.name)

else:
    file_path = files[0]

    print("Loading file:", file_path)

    df = pd.read_csv(file_path)

    print("\nAvailable columns:")
    print(df.columns.tolist())

    print("\nTotal schemes:", len(df))

    print("\nAll manager-provided schemes:")

    for _, row in df.iterrows():
        print(row.to_dict())
        print("\nUNIQUE FUND HOUSES:")
print(df["fund_house"].unique())

print("\nUNIQUE CATEGORIES:")
print(df["category"].unique())

print("\nUNIQUE SUB-CATEGORIES:")
print(df["sub_category"].unique())

print("\nUNIQUE RISK CATEGORIES:")
print(df["risk_category"].unique())
# AMFI Code Validation

nav_file = next(RAW_DIR.glob("*02_nav_history.csv"))
nav_df = pd.read_csv(nav_file)

fund_codes = set(df["amfi_code"].astype(str))
nav_codes = set(nav_df["amfi_code"].astype(str))

missing_codes = fund_codes - nav_codes

print("\nAMFI CODE VALIDATION")
print("Total fund master codes:", len(fund_codes))
print("Total NAV history codes:", len(nav_codes))
print("Missing codes in NAV history:", len(missing_codes))

if missing_codes:
    print("Missing AMFI codes:", missing_codes)
else:
    print("All AMFI codes are available in NAV history.")
    print("\nUNIQUE FUND HOUSES:")
print(df["fund_house"].unique())

print("\nAMFI SCHEME CODE DETAILS:")
print("AMFI codes identify individual mutual fund schemes.")
print("Each scheme has a unique numerical scheme code.")
print("The same fund house may have multiple scheme codes.")
print("\nMANAGER SCHEME CODE CHECK:")

target_codes = [125497, 119551, 120503, 118632, 119092, 120841]

print(
    df[df["amfi_code"].isin(target_codes)][
        ["amfi_code", "fund_house", "scheme_name"]
    ].to_string(index=False)
)