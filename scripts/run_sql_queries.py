import sqlite3
from pathlib import Path

db_path = "data/db/bluestock_mf.db"
sql_file = Path("sql/queries.sql")

conn = sqlite3.connect(db_path)

sql_content = sql_file.read_text(encoding="utf-8")

# Remove SQL comment lines
lines = [
    line for line in sql_content.splitlines()
    if not line.strip().startswith("--")
]

clean_sql = "\n".join(lines)

# Separate queries
queries = [
    q.strip()
    for q in clean_sql.split(";")
    if q.strip()
]

print("=" * 60)
print("BLUESTOCK - ANALYTICAL SQL QUERY EXECUTION")
print("=" * 60)

print("\nTotal Queries Found:", len(queries))

for i, query in enumerate(queries, 1):

    try:
        cursor = conn.execute(query)
        rows = cursor.fetchall()

        print(f"\nQUERY {i}")
        print("-" * 60)

        for row in rows[:10]:
            print(row)

        print("\nTotal Result Rows:", len(rows))

    except sqlite3.Error as error:
        print(f"\nQUERY {i} FAILED:", error)

conn.close()

print("\nALL QUERIES EXECUTION COMPLETED")