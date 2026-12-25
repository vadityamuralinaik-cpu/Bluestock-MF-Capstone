import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "processed"

sharpe_df = pd.read_csv(DATA_PATH / "sharpe_ratio_report.csv")

fund_master_df = pd.read_csv(DATA_PATH / "clean_fund_master.csv")

recommender_data = sharpe_df.merge(
    fund_master_df[
        ["amfi_code", "scheme_name", "risk_category"]
    ],
    on="amfi_code",
    how="inner"
)

risk_mapping = {
    "Low": ["Low"],
    "Moderate": ["Moderate", "Moderately High"],
    "High": ["High", "Very High"]
}

risk_appetite = input(
    "Enter Risk Appetite (Low / Moderate / High): "
).strip().title()

if risk_appetite in risk_mapping:

    recommendations = recommender_data[
        recommender_data["risk_category"].isin(
            risk_mapping[risk_appetite]
        )
    ].sort_values(
        "Sharpe_Ratio",
        ascending=False
    ).head(3)

    print("\nTOP 3 MUTUAL FUND RECOMMENDATIONS")

    print(
        recommendations[
            ["scheme_name", "risk_category", "Sharpe_Ratio"]
        ].to_string(index=False)
    )

else:
    print("Invalid Risk Appetite!")