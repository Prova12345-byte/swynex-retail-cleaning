
from pathlib import Path
import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent.parent
CLEAN_FILE = PROJECT_DIR / "data" / "processed" / "retail-sales-clean.csv"


def run_validation():
    df = pd.read_csv(
        CLEAN_FILE,
        dtype="string",
        keep_default_na=False
    )

    # Validate dates
    dates = pd.to_datetime(
        df["date"],
        format="%Y-%m-%d",
        errors="coerce"
    )

    # Validate numeric fields
    quantity = pd.to_numeric(df["quantity"], errors="coerce")
    unit_price = pd.to_numeric(df["unit_price"], errors="coerce")
    unit_cost = pd.to_numeric(df["unit_cost"], errors="coerce")
    returned = pd.to_numeric(df["returned"], errors="coerce")
    revenue = pd.to_numeric(df["revenue"], errors="coerce")

    # Define validation checks
    checks = {
        "Correct record count": len(df) == 483,
        "No exact duplicate rows": not df.duplicated().any(),
        "No invalid dates": dates.notna().all(),
        "No missing unit prices": df["unit_price"].str.strip().ne("").all(),
        "No missing quantities": quantity.notna().all(),
        "No missing unit costs": unit_cost.notna().all(),
        "Categories standardized": df["category"].isin(
            ["Electronics", "Home", "Office", "Accessories"]
        ).all(),
        "Returned transactions have blank revenue": (
            revenue[returned.eq(1)].isna().all()
        ),
        "Non-returned transactions have revenue": (
            revenue[returned.eq(0)].notna().all()
        ),
        "Revenue calculation is correct": (
            (
                revenue[returned.eq(0)]
                - (quantity[returned.eq(0)] * unit_price[returned.eq(0)])
            ).abs() < 0.005
        ).all()
    }

    return checks


if __name__ == "__main__":
    checks = run_validation()

    print("\n========== FINAL DATA QUALITY VALIDATION ==========")

    for check, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'}: {check}")

    passed_count = sum(checks.values())

    print("\n========== VALIDATION SUMMARY ==========")
    print(f"Total checks: {len(checks)}")
    print(f"Passed: {passed_count}")
    print(f"Failed: {len(checks) - passed_count}")

    if not all(checks.values()):
        raise AssertionError("Final dataset validation failed.")

    print("\nAll validation checks passed.")
