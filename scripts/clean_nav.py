import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Find manager-provided NAV history file
nav_files = list(RAW_DIR.glob("*02_nav_history.csv"))

if not nav_files:
    raise FileNotFoundError("Manager NAV history CSV not found.")

nav_file = nav_files[0]

print("Loading:", nav_file.name)

# Load source data
df = pd.read_csv(nav_file)

print("\nOriginal Shape:", df.shape)

# Parse date and validate NAV
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Remove invalid dates and NAV values
df = df.dropna(subset=["amfi_code", "date", "nav"])
df = df[df["nav"] > 0]

# Sort records
df = df.sort_values(["amfi_code", "date"])

# Remove duplicate scheme-date records
df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# Forward-fill NAV for weekends and holidays
cleaned_groups = []

for code, group in df.groupby("amfi_code"):

    group = group.set_index("date").sort_index()

    # Create daily calendar
    daily_dates = pd.date_range(
        start=group.index.min(),
        end=group.index.max(),
        freq="D"
    )

    group = group.reindex(daily_dates)

    group["amfi_code"] = code
    group["nav"] = group["nav"].ffill()

    group.index.name = "date"

    cleaned_groups.append(group.reset_index())

# Combine all schemes
clean_nav = pd.concat(
    cleaned_groups,
    ignore_index=True
)

# Final validation
clean_nav = clean_nav[
    clean_nav["nav"].notna() &
    (clean_nav["nav"] > 0)
]

clean_nav = clean_nav[
    ["amfi_code", "date", "nav"]
]

# Save cleaned dataset
output_file = PROCESSED_DIR / "clean_nav.csv"

clean_nav.to_csv(output_file, index=False)

print("\nNAV CLEANING COMPLETED")
print("Original rows:", len(pd.read_csv(nav_file)))
print("Cleaned rows:", len(clean_nav))
print("Unique schemes:", clean_nav["amfi_code"].nunique())
print("Missing values:\n", clean_nav.isnull().sum())
print("Invalid NAV values:", (clean_nav["nav"] <= 0).sum())
print("Saved:", output_file)