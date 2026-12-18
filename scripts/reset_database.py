import sqlite3
import shutil
from pathlib import Path

# Project paths
db_path = Path("data/db/bluestock_mf.db")
backup_path = Path("data/db/bluestock_mf_backup.db")
schema_path = Path("sql/schema.sql")

# Check schema file
if not schema_path.exists():
    raise FileNotFoundError("schema.sql file not found!")

# Backup existing database
if db_path.exists():
    shutil.copy2(db_path, backup_path)
    print("Old database backup created:", backup_path)

# Remove old database
if db_path.exists():
    db_path.unlink()

# Create fresh database
connection = sqlite3.connect(db_path)

# Enable foreign keys
connection.execute("PRAGMA foreign_keys = ON")

# Execute corrected schema
schema = schema_path.read_text(encoding="utf-8")
connection.executescript(schema)

# Verify tables
tables = connection.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""").fetchall()

print("\nDATABASE CREATED SUCCESSFULLY!")
print("\nTables Created:")

for table in tables:
    print("-", table[0])

connection.close()

print("\nDatabase Location:", db_path)