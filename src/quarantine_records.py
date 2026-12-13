
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "processed" / "retail-sales-deduplicated.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"

ACCEPTED_FILE = OUTPUT_DIR / "retail-sales-accepted.csv"
QUARANTINE_FILE = OUTPUT_DIR / "retail-sales-quarantine.csv"

# Load deduplicated data
df = pd.read_csv(
    INPUT_FILE,
    dtype="string",
    keep_default_na=False
)

# Identify invalid dates and missing unit prices
parsed_dates = pd.to_datetime(
    df["date"].str.strip(),
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_date = parsed_dates.isna()
missing_price = df["unit_price"].str.strip().eq("")

# Quarantine a row if either condition is true
quarantine_mask = invalid_date | missing_price

# Create separate datasets
accepted = df.loc[~quarantine_mask].copy()
quarantine = df.loc[quarantine_mask].copy()

# Document the reason for quarantine
quarantine["quarantine_reason"] = ""

quarantine.loc[
    invalid_date.loc[quarantine.index] & missing_price.loc[quarantine.index],
    "quarantine_reason"
] = "Invalid date and missing unit_price"

quarantine.loc[
    invalid_date.loc[quarantine.index] & ~missing_price.loc[quarantine.index],
    "quarantine_reason"
] = "Invalid date"

quarantine.loc[
    ~invalid_date.loc[quarantine.index] & missing_price.loc[quarantine.index],
    "quarantine_reason"
] = "Missing unit_price"

# Standardize category labels in accepted records
accepted["category"] = accepted["category"].str.strip().str.title()

# Save both files
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

accepted.to_csv(ACCEPTED_FILE, index=False)
quarantine.to_csv(QUARANTINE_FILE, index=False)

# Report results
print("\n========== QUARANTINE REPORT ==========")
print(f"Deduplicated records: {len(df)}")
print(f"Accepted records: {len(accepted)}")
print(f"Quarantined records: {len(quarantine)}")

print("\n========== QUARANTINE REASONS ==========")
print(quarantine["quarantine_reason"].value_counts().to_string())

print("\n========== RECONCILIATION ==========")
print(f"Accepted + quarantined: {len(accepted) + len(quarantine)}")
print(f"Expected total: {len(df)}")

print("\n========== CATEGORY STANDARDIZATION ==========")
print(accepted["category"].value_counts().to_string())

print("\nSaved files:")
print(ACCEPTED_FILE)
print(QUARANTINE_FILE)
