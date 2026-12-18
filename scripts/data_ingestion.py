import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

# Manager-provided datasets
csv_files = list(RAW_DIR.glob("*.csv"))

manager_files = [
    file for file in csv_files
    if any(name in file.name for name in [
        "01_fund_master",
        "02_nav_history",
        "03_aum_by_fund_house",
        "04_monthly_sip_inflows",
        "05_category_inflows",
        "06_industry_folio_count",
        "07_scheme_performance",
        "08_investor_transactions",
        "09_portfolio_holdings",
        "10_benchmark_indices"
    ])
]

print("BLUESTOCK MUTUAL FUND ANALYTICS")
print("DATA INGESTION - DAY 1")
print("=" * 60)

print("Total manager datasets found:", len(manager_files))

# Load all 10 datasets
for file in manager_files:
    print("\n" + "=" * 60)
    print("DATASET:", file.name)

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nMissing Values:")
    print(df.isnull().sum())


# Fund Master Exploration
fund_file = next(
    file for file in manager_files
    if "01_fund_master" in file.name
)

fund_master = pd.read_csv(fund_file)

print("\n" + "=" * 60)
print("FUND MASTER EXPLORATION")

for column in [
    "fund_house",
    "category",
    "sub_category",
    "risk_category"
]:
    if column in fund_master.columns:
        print(f"\nUnique {column}:")
        print(fund_master[column].dropna().unique())
    else:
        print(f"\nColumn not found: {column}")

print("\nFUND MASTER COLUMN NAMES:")
print(fund_master.columns.tolist())

print("\nDATA INGESTION COMPLETED")