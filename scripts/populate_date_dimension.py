import sqlite3
import pandas as pd
from pathlib import Path

db_path = Path("data/db/bluestock_mf.db")

conn = sqlite3.connect(db_path)

# Collect dates from NAV and Transactions
nav_dates = pd.read_sql_query(
    "SELECT DISTINCT date FROM fact_nav",
    conn
)

transaction_dates = pd.read_sql_query(
    "SELECT DISTINCT transaction_date FROM fact_transactions",
    conn
)

# Standardize dates
nav_dates["date"] = pd.to_datetime(
    nav_dates["date"], errors="coerce"
)

transaction_dates["date"] = pd.to_datetime(
    transaction_dates["transaction_date"], errors="coerce"
)

# Combine both date columns
all_dates = pd.concat([
    nav_dates["date"],
    transaction_dates["date"]
])

all_dates = all_dates.dropna().drop_duplicates().sort_values()

# Create date dimension
date_dimension = pd.DataFrame({
    "date": all_dates.dt.strftime("%Y-%m-%d"),
    "year": all_dates.dt.year,
    "month": all_dates.dt.month,
    "month_name": all_dates.dt.month_name(),
    "quarter": all_dates.dt.quarter,
    "is_weekday": (all_dates.dt.dayofweek < 5).astype(int)
})

# Insert into SQLite
date_dimension.to_sql(
    "dim_date",
    conn,
    if_exists="append",
    index=False
)

print("=" * 55)
print("DATE DIMENSION POPULATED SUCCESSFULLY")
print("=" * 55)

print("Total Dates Inserted:", len(date_dimension))

print("\nFirst 5 Records:")
print(date_dimension.head())

print("\nDIM_DATE ROW COUNT:")

count = conn.execute(
    "SELECT COUNT(*) FROM dim_date"
).fetchone()[0]

print(count)

conn.close()