import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA_PATH = Path("data/processed/fund_master_cleaned.csv")

df = pd.read_csv(DATA_PATH)

print("\n--- DATASET SHAPE ---")
print(df.shape)

print("\n--- FIRST 10 RECORDS ---")
print(df.head(10))

print("\n--- COLUMN INFORMATION ---")
print(df.info())

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe(include="all"))

print("\n--- UNIQUE SCHEMES ---")
print(df["schemeCode"].nunique())

print("\nEDA COMPLETED!")

# Scheme Availability Analysis

import matplotlib.pyplot as plt
# ISIN Availability Analysis

import matplotlib.pyplot as plt

columns = {
    "isinGrowth": "Growth ISIN Availability",
    "isinDivReinvestment": "Dividend Reinvestment Availability"
}

for column, title in columns.items():

    status = df[column].fillna("Not Available").astype(str).str.strip()

    available = (
        status.ne("Not Available") &
        status.ne("")
    ).sum()

    unavailable = len(df) - available

    counts = pd.Series({
        "Available": available,
        "Not Available": unavailable
    })

    plt.figure(figsize=(7, 5))
    counts.plot(kind="bar")

    plt.title(title)
    plt.xlabel("ISIN Status")
    plt.ylabel("Number of Schemes")
    plt.xticks(rotation=0)

    plt.tight_layout()

    filename = column + "_availability.png"
    plt.savefig(filename)
    plt.show()

    print(f"\n{title}")
    print(counts)