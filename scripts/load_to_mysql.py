
import pandas as pd
import mysql.connector
from pathlib import Path
from getpass import getpass

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "processed" / "fund_master_cleaned.csv"

# Read cleaned CSV
df = pd.read_csv(DATA_FILE)

print("Total records:", len(df))

try:
    # Connect to MySQL
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=getpass("Enter MySQL password:"),
        database="bluestock_mf",
        port=3306
    )

    cursor = conn.cursor()

    # Prepare SQL query
    sql = """
    INSERT INTO mutual_funds
    (schemeCode, schemeName, isinGrowth, isinDivReinvestment)
    VALUES (%s, %s, %s, %s)
    ON DUPLICATE KEY UPDATE
    schemeName = VALUES(schemeName),
    isinGrowth = VALUES(isinGrowth),
    isinDivReinvestment = VALUES(isinDivReinvestment)
    """

    # Convert missing values to None
    df = df.astype(object).where(pd.notna(df), None)

    records = list(df.itertuples(index=False, name=None))

    # Insert records in batches
    batch_size = 1000

    for i in range(0, len(records), batch_size):
        batch = records[i:i + batch_size]
        cursor.executemany(sql, batch)
        conn.commit()
        print(f"Inserted: {min(i + batch_size, len(records))}")

    print("Data loaded successfully!")

except mysql.connector.Error as e:
    print("MySQL Error:", e)

finally:
    if 'conn' in locals() and conn.is_connected():
        cursor.close()
        conn.close()
