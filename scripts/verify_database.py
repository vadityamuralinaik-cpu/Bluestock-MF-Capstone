import sqlite3
from pathlib import Path

db_path = Path("data/db/bluestock_mf.db")

conn = sqlite3.connect(db_path)

# Enable foreign key checking
conn.execute("PRAGMA foreign_keys = ON")

print("=" * 60)
print("BLUESTOCK - DATABASE INTEGRITY CHECK")
print("=" * 60)

# Check all tables
tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
      AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""").fetchall()

print("\nTOTAL TABLES:", len(tables))

# Check row counts
print("\nTABLE ROW COUNTS:")

for (table,) in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count}")

# Check date dimension
date_count = conn.execute(
    "SELECT COUNT(*) FROM dim_date"
).fetchone()[0]

print("\nDIM_DATE ROWS:", date_count)

# Check foreign key violations
fk_errors = conn.execute(
    "PRAGMA foreign_key_check"
).fetchall()

print("\nFOREIGN KEY VIOLATIONS:", len(fk_errors))

for error in fk_errors[:10]:
    print(error)

if not fk_errors:
    print("Foreign Key Status: PASSED")
else:
    print("Foreign Key Status: NEEDS CORRECTION")

conn.close()

print("\nDATABASE INTEGRITY CHECK COMPLETED")