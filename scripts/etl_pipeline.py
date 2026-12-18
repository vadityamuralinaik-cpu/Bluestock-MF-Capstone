
import requests
import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
DB_DIR = BASE_DIR / "data" / "db"

RAW_DIR.mkdir(parents=True, exist_ok=True)
DB_DIR.mkdir(parents=True, exist_ok=True)

# Fetch mutual fund scheme list
def extract_fund_list():
    url = "https://api.mfapi.in/mf"
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    funds = pd.DataFrame(response.json())
    funds.to_csv(RAW_DIR / "fund_master.csv", index=False)

    print("Fund list downloaded:", len(funds))
    return funds

if __name__ == "__main__":
    extract_fund_list()
