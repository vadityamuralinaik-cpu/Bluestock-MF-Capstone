import requests
import pandas as pd

URL = "https://api.mfapi.in/mf"

print("Fetching complete MFAPI scheme list...")

response = requests.get(URL, timeout=60)
response.raise_for_status()

schemes = pd.DataFrame(response.json())

print("\nTotal schemes available:", len(schemes))

# Manager required schemes
targets = {
    "HDFC Top 100": ["HDFC", "Top 100"],
    "SBI Bluechip": ["SBI", "Bluechip"],
    "ICICI Bluechip": ["ICICI", "Bluechip"],
    "Nippon Large Cap": ["Nippon", "Large Cap"],
    "Axis Bluechip": ["Axis", "Bluechip"],
    "Kotak Bluechip": ["Kotak", "Bluechip"]
}

print("\n========== SCHEME SEARCH RESULTS ==========")

for fund_name, keywords in targets.items():

    print(f"\n{fund_name}:")

    mask = schemes["schemeName"].str.contains(
        keywords[0], case=False, na=False
    )

    for keyword in keywords[1:]:
        mask &= schemes["schemeName"].str.contains(
            keyword, case=False, na=False
        )

    results = schemes[mask]

    if results.empty:
        print("No matching scheme found.")
    else:
        print(results[["schemeCode", "schemeName"]].to_string(index=False))

# Check manager-provided codes
manager_codes = [125497, 119551, 120503, 118632, 119092, 120841]

print("\n========== MANAGER CODE VALIDATION ==========")

for code in manager_codes:

    result = schemes[schemes["schemeCode"] == code]

    if result.empty:
        print(code, "-> NOT FOUND")
    else:
        print(result[["schemeCode", "schemeName"]].to_string(index=False))
        print("\n========== BROADER SCHEME SEARCH ==========")

search_terms = [
    "HDFC Top",
    "HDFC Large Cap",
    "SBI Bluechip",
    "SBI Large Cap",
    "Axis Bluechip",
    "Axis Large Cap",
    "Kotak Bluechip",
    "Kotak Large Cap"
]

for term in search_terms:

    print(f"\nSEARCH: {term}")

    result = schemes[
        schemes["schemeName"].str.contains(
            term, case=False, na=False
        )
    ]

    if result.empty:
        print("No matching scheme found.")
    else:
        print(
            result[["schemeCode", "schemeName"]]
            .to_string(index=False)
        )
        import requests

candidate_codes = {
    102000: "HDFC Large Cap",
    103504: "SBI Large Cap",
    108466: "ICICI Prudential Large Cap",
    106235: "Nippon India Large Cap",
    112277: "Axis Large Cap",
    114458: "Kotak Large Cap"
}

print("\n========== FINAL API CODE VERIFICATION ==========")

for code, expected_name in candidate_codes.items():

    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()
        actual_name = result["meta"]["scheme_name"]

        print("\nCode:", code)
        print("Expected:", expected_name)
        print("API Name:", actual_name)

    except Exception as error:
        print("Error for", code, ":", error)