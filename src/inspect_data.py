
from pathlib import Path
import pandas as pd

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_FILE = PROJECT_DIR / "data" / "raw" / "retail-sales-raw.csv"

# Read original data as text
df = pd.read_csv(
    RAW_FILE,
    dtype="string",
    keep_default_na=False
)

print("\n========== 1. DATASET SIZE ==========")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")

# Exact duplicate rows
print("\n========== 2. DUPLICATE CHECK ==========")
duplicate_count = df.duplicated().sum()
print(f"Exact duplicate rows: {duplicate_count}")

# Missing and blank values
print("\n========== 3. MISSING VALUE CHECK ==========")
for column in df.columns:
    blanks = df[column].str.strip().eq("").sum()
    print(f"{column}: {blanks}")

# Date validation
print("\n========== 4. DATE VALIDATION ==========")
parsed_dates = pd.to_datetime(
    df["date"].str.strip(),
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_dates = parsed_dates.isna()

print(f"Invalid dates: {invalid_dates.sum()}")

if invalid_dates.any():
    print("\nInvalid date examples:")
    print(df.loc[invalid_dates, "date"].head(10).to_string(index=False))

# Numeric validation
print("\n========== 5. NUMERIC VALIDATION ==========")

for column in ["quantity", "unit_price", "unit_cost"]:
    converted = pd.to_numeric(
        df[column].str.strip(),
        errors="coerce"
    )

    invalid = converted.isna()
    print(f"{column}: {invalid.sum()} invalid values")

# Whitespace inspection
print("\n========== 6. WHITESPACE CHECK ==========")

for column in df.columns:
    values = df[column]
    whitespace_count = (
        values.ne(values.str.strip())
    ).sum()

    print(f"{column}: {whitespace_count} values with surrounding spaces")

# Category inspection
print("\n========== 7. CATEGORY VALUES ==========")
print(df["category"].value_counts(dropna=False).to_string())

# Returned inspection
print("\n========== 8. RETURNED VALUES ==========")
print(df["returned"].value_counts(dropna=False).to_string())

print("\n========== AUDIT COMPLETE ==========")
