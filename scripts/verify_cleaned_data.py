import pandas as pd
from pathlib import Path

file_path = Path("data/raw/1788499983024-b042c300-01_fund_master.csv")

df = pd.read_csv(file_path)

print("ORIGINAL FUND MASTER SHAPE:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nFIRST 5 ROWS:")
print(df.head())

print("\nDATA TYPES:")
print(df.dtypes)