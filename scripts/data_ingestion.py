import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

# Manager-provided datasets
csv_files = list(RAW_DIR.glob("*.csv"))

# Exclude API-generated CSV files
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

print("\nDATA INGESTION COMPLETED")