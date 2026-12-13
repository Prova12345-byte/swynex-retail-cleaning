
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = PROJECT_DIR / "data" / "raw" / "retail-sales-raw.csv"
OUTPUT_DIR = PROJECT_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "retail-sales-deduplicated.csv"

# Load original data without changing its values
df = pd.read_csv(
    RAW_FILE,
    dtype="string",
    keep_default_na=False
)

# Remove exact duplicate rows, keeping the first occurrence
original_count = len(df)
df_clean = df.drop_duplicates(keep="first").copy()
removed_count = original_count - len(df_clean)

# Create output directory if necessary
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Save a separate working copy
df_clean.to_csv(OUTPUT_FILE, index=False)

# Check remaining data-quality issues
parsed_dates = pd.to_datetime(
    df_clean["date"].str.strip(),
    format="%Y-%m-%d",
    errors="coerce"
)

missing_prices = df_clean["unit_price"].str.strip().eq("").sum()
invalid_dates = parsed_dates.isna().sum()

print("\n========== DUPLICATE REMOVAL REPORT ==========")
print(f"Original rows: {original_count}")
print(f"Duplicate copies removed: {removed_count}")
print(f"Rows after deduplication: {len(df_clean)}")

print("\n========== REMAINING ISSUES ==========")
print(f"Invalid dates: {invalid_dates}")
print(f"Missing unit prices: {missing_prices}")

print("\nSaved working copy:")
print(OUTPUT_FILE)
