
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "data" / "processed" / "retail-sales-accepted.csv"
OUTPUT_FILE = PROJECT_DIR / "data" / "processed" / "retail-sales-clean.csv"

# Load accepted records
df = pd.read_csv(
    INPUT_FILE,
    dtype="string",
    keep_default_na=False
)

# Convert numeric columns
df["quantity"] = pd.to_numeric(df["quantity"], errors="raise")
df["unit_price"] = pd.to_numeric(df["unit_price"], errors="raise")
df["unit_cost"] = pd.to_numeric(df["unit_cost"], errors="raise")
df["returned"] = pd.to_numeric(df["returned"], errors="raise")

# Validate return indicators
if not df["returned"].isin([0, 1]).all():
    raise ValueError("Unexpected values found in returned column.")

# Calculate revenue only for non-returned transactions
df["revenue"] = pd.NA

non_returned = df["returned"].eq(0)

df.loc[non_returned, "revenue"] = (
    df.loc[non_returned, "quantity"]
    * df.loc[non_returned, "unit_price"]
)

# Save final clean dataset
df.to_csv(OUTPUT_FILE, index=False)

# Summary
print("\n========== REVENUE CALCULATION REPORT ==========")
print(f"Accepted records: {len(df)}")
print(f"Non-returned transactions: {non_returned.sum()}")
print(f"Returned transactions: {(~non_returned).sum()}")
print(f"Revenue calculations performed: {df['revenue'].notna().sum()}")

print("\n========== REVENUE SUMMARY ==========")
print(f"Total revenue: {df['revenue'].sum():,.2f}")
print(f"Average transaction revenue: {df.loc[non_returned, 'revenue'].mean():,.2f}")

print("\n========== OUTPUT ==========")
print(f"Saved clean dataset: {OUTPUT_FILE}")
