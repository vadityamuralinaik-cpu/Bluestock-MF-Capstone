import pandas as pd
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine

# Database connection
db_path = Path("data/db/bluestock_mf.db")
engine = create_engine(f"sqlite:///{db_path}")

# Processed data folder
data_path = Path("data/processed")

# CSV to SQLite table mapping
datasets = {
    "clean_fund_master.csv": "dim_fund",
    "clean_nav.csv": "fact_nav",
    "clean_transactions.csv": "fact_transactions",
    "clean_performance.csv": "fact_performance",
    "clean_aum.csv": "fact_aum",
    "clean_monthly_sip.csv": "fact_sip",
    "clean_category_inflows.csv": "fact_category_inflows",
    "clean_folio_count.csv": "fact_folio_count",
    "clean_portfolio_holdings.csv": "fact_portfolio_holdings",
    "clean_benchmark_indices.csv": "fact_benchmark"
}

print("=" * 60)
print("BLUESTOCK - DATABASE LOADING")
print("=" * 60)

for filename, table_name in datasets.items():

    file_path = data_path / filename

    df = pd.read_csv(file_path)

    # Load data into SQLite
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False,
        chunksize=5000
    )

    print(f"\nLoaded: {filename}")
    print(f"Table: {table_name}")
    print(f"Rows: {len(df)}")

print("\n" + "=" * 60)
print("DATABASE LOADING COMPLETED")
print("=" * 60)

# Verify row counts
with sqlite3.connect(db_path) as conn:

    print("\nDATABASE ROW COUNT VERIFICATION")

    for table in datasets.values():

        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        print(f"{table}: {count}")

engine.dispose()