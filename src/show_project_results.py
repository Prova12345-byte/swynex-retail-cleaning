
from pathlib import Path
import pandas as pd
from verify_clean_data import run_validation

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

RAW_FILE = DATA_DIR / "raw" / "retail-sales-raw.csv"
DEDUP_FILE = DATA_DIR / "processed" / "retail-sales-deduplicated.csv"
ACCEPTED_FILE = DATA_DIR / "processed" / "retail-sales-accepted.csv"
QUARANTINE_FILE = DATA_DIR / "processed" / "retail-sales-quarantine.csv"
CLEAN_FILE = DATA_DIR / "processed" / "retail-sales-clean.csv"

# Load project datasets
raw = pd.read_csv(RAW_FILE)
deduplicated = pd.read_csv(DEDUP_FILE)
accepted = pd.read_csv(ACCEPTED_FILE)
quarantine = pd.read_csv(QUARANTINE_FILE)
clean = pd.read_csv(CLEAN_FILE)

# Calculate cleaning results
original_count = len(raw)
duplicate_count = original_count - len(deduplicated)
accepted_count = len(accepted)
quarantine_count = len(quarantine)

# Calculate revenue results
returned = pd.to_numeric(clean["returned"], errors="coerce")
revenue = pd.to_numeric(clean["revenue"], errors="coerce")

non_returned_count = int(returned.eq(0).sum())
returned_count = int(returned.eq(1).sum())

total_revenue = revenue.sum()
average_revenue = revenue.mean()

# Run actual validation checks
checks = run_validation()
total_checks = len(checks)
passed_checks = sum(checks.values())
failed_checks = total_checks - passed_checks

# Display report
print("\n" + "=" * 58)
print("       RETAIL SALES DATA CLEANING - PROJECT RESULTS")
print("=" * 58)

print("\n[ DATASET OVERVIEW ]")
print(f"Original records inspected       : {original_count}")
print(f"Records after deduplication      : {len(deduplicated)}")

print("\n[ DATA CLEANING RESULTS ]")
print(f"Exact duplicate copies removed   : {duplicate_count}")
print(f"Records quarantined              : {quarantine_count}")
print(f"Accepted records                 : {accepted_count}")

print("\n[ RECORD RECONCILIATION ]")
print(
    f"{original_count} = {duplicate_count} duplicates + "
    f"{quarantine_count} quarantined + {accepted_count} accepted"
)

print("\n[ REVENUE ANALYSIS ]")
print(f"Non-returned transactions        : {non_returned_count}")
print(f"Returned transactions            : {returned_count}")
print(f"Total calculated revenue         : {total_revenue:,.2f}")
print(f"Average transaction revenue      : {average_revenue:,.2f}")

print("\n[ FINAL DATA QUALITY VALIDATION ]")
for name, passed in checks.items():
    print(f"{'PASS' if passed else 'FAIL'}: {name}")

print("\n[ VALIDATION SUMMARY ]")
print(f"Total checks                     : {total_checks}")
print(f"Passed                           : {passed_checks}")
print(f"Failed                           : {failed_checks}")
print(
    f"Overall status                   : "
    f"{'ALL CHECKS PASSED' if failed_checks == 0 else 'VALIDATION FAILED'}"
)

print("\n" + "=" * 58)
print("             PROJECT PROCESSING COMPLETE")
print("=" * 58)

if failed_checks:
    raise AssertionError("Project validation failed.")
