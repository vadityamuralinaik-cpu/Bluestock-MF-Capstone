import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load original manager datasets
fund_master = pd.read_csv(
    RAW_DIR / "1788499983024-b042c300-01_fund_master.csv"
)

nav_history = pd.read_csv(
    RAW_DIR / "1788499983331-4389156d-02_nav_history.csv"
)

# Validate required columns
print("Fund Master Columns:", fund_master.columns.tolist())
print("NAV History Columns:", nav_history.columns.tolist())

# Convert AMFI codes into numeric values
fund_codes = set(
    pd.to_numeric(fund_master["amfi_code"], errors="coerce")
    .dropna()
    .astype(int)
)

nav_codes = set(
    pd.to_numeric(nav_history["amfi_code"], errors="coerce")
    .dropna()
    .astype(int)
)

# Compare AMFI codes
matched_codes = fund_codes.intersection(nav_codes)
missing_codes = sorted(fund_codes - nav_codes)

# Display results
print("\n--- AMFI CODE VALIDATION ---")
print("Total Fund Master Codes:", len(fund_codes))
print("Matched Codes:", len(matched_codes))
print("Missing Codes:", len(missing_codes))

if missing_codes:
    print("\nMissing AMFI Codes:")
    print(missing_codes)
else:
    print("\nAll AMFI codes are available in NAV history.")

# Save validation report
report = pd.DataFrame({
    "Validation": [
        "Total Fund Master Codes",
        "Matched Codes",
        "Missing Codes"
    ],
    "Count": [
        len(fund_codes),
        len(matched_codes),
        len(missing_codes)
    ]
})

report.to_csv(
    REPORT_DIR / "amfi_code_validation.csv",
    index=False
)

print("\nValidation report saved successfully!")