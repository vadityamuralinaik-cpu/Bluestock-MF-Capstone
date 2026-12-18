
import requests
import pandas as pd
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# Verified MFAPI scheme codes
SCHEMES = {
    119018: "HDFC_Top_100_Direct",
    103504: "SBI_Bluechip",
    108466: "ICICI_Bluechip",
    106235: "Nippon_Large_Cap",
    112277: "Axis_Bluechip",
    114458: "Kotak_Bluechip"
}

all_nav_data = []
validation_results = []

for code, fund_name in SCHEMES.items():

    url = f"https://api.mfapi.in/mf/{code}"

    print("\n--------------------------------")
    print("Fetching:", fund_name)
    print("Scheme Code:", code)

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        actual_name = result.get("meta", {}).get(
            "scheme_name", "Unknown"
        )

        nav_records = result.get("data", [])

        if not nav_records:
            print("No NAV records found.")
            continue

        df = pd.DataFrame(nav_records)

        df["scheme_code"] = code
        df["scheme_name"] = actual_name

        # Save individual raw NAV file
        output_file = RAW_DIR / f"{code}_{fund_name}_NAV.csv"
        df.to_csv(output_file, index=False)

        all_nav_data.append(df)

        validation_results.append({
            "scheme_code": code,
            "expected_scheme": fund_name,
            "actual_scheme": actual_name,
            "nav_records": len(df),
            "status": "FETCHED"
        })

        print("API Scheme Name:", actual_name)
        print("NAV Records:", len(df))
        print("Saved:", output_file.name)

    except requests.RequestException as error:
        print("API Error:", error)

# Save combined NAV data
if all_nav_data:

    final_df = pd.concat(all_nav_data, ignore_index=True)

    combined_file = RAW_DIR / "live_nav_verified_schemes.csv"
    final_df.to_csv(combined_file, index=False)

    print("\nTotal NAV Records:", len(final_df))
    print("Combined File:", combined_file.name)

else:
    print("\nNo NAV data fetched.")

# Save validation report
validation_df = pd.DataFrame(validation_results)

report_file = RAW_DIR / "nav_scheme_validation_verified.csv"
validation_df.to_csv(report_file, index=False)

print("\nNAV FETCH SUMMARY")
print(validation_df.to_string(index=False))

print("\nNAV FETCHING COMPLETED")
