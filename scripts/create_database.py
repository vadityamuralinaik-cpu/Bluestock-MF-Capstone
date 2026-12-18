import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DB_FOLDER = BASE_DIR / "data" / "db"
DB_PATH = DB_FOLDER / "bluestock_mf.db"
SCHEMA_PATH = BASE_DIR / "sql" / "schema.sql"

# Create database folder
DB_FOLDER.mkdir(parents=True, exist_ok=True)

# Read schema
with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

# Create database and tables
connection = sqlite3.connect(DB_PATH)

try:
    connection.executescript(schema)
    connection.commit()

    print("DATABASE CREATED SUCCESSFULLY!")

    cursor = connection.cursor()
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        ORDER BY name
    """)

    print("\nTables created:")
    for table in cursor.fetchall():
        print("-", table[0])

finally:
    connection.close()

print("\nDatabase location:", DB_PATH)