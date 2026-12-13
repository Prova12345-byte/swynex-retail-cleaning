
# SWYNEX Technologies – Retail Sales Data Cleaning and Preparation

## Project Overview

This project focuses on cleaning, validating, and preparing a synthetic retail sales dataset using Python and pandas.

The objective was to identify data-quality issues, remove exact duplicate records, handle invalid and missing values, standardize categorical data, calculate transaction revenue, and validate the resulting dataset.

The project follows a reproducible data-cleaning workflow while preserving the original raw dataset.

## Tools and Technologies

- Python 3
- Pandas
- OpenPyXL
- Visual Studio Code
- PowerShell

## Dataset

**Input files:**

- `retail-sales-raw.csv`
- `data-dictionary.xlsx`

The original dataset contained 525 records and 8 columns.

The dataset included transaction identifiers, dates, regions, product categories, quantities, unit prices, unit costs, and return indicators.

## Project Structure

```text
swynex-retail-cleaning/
│
├── data/
│   ├── raw/
│   │   ├── retail-sales-raw.csv
│   │   └── data-dictionary.xlsx
│   │
│   └── processed/
│       ├── retail-sales-deduplicated.csv
│       ├── retail-sales-accepted.csv
│       ├── retail-sales-quarantine.csv
│       └── retail-sales-clean.csv
│
├── src/
│   ├── inspect_data.py
│   ├── remove_duplicates.py
│   ├── quarantine_records.py
│   ├── calculate_revenue.py
│   ├── verify_clean_data.py
│   ├── test_input_validation.py
│   └── test_constraint_violation.py
│
├── reports/
│   ├── validation-template.csv
│   └── quality-log.txt
│
├── .venv/
├── requirements.txt
└── README.md
```

## Data Cleaning Workflow

### 1. Data Inspection

The original CSV was loaded using pandas, preserving source values as text during initial inspection.

The inspection covered:

- Dataset dimensions and column names
- Missing values
- Exact duplicate records
- Invalid date values
- Numeric field validation
- Category inconsistencies
- Surrounding whitespace

### 2. Duplicate Removal

Exact duplicate rows were identified across all original fields.

The first occurrence of each duplicate was retained, and subsequent exact copies were removed.

### 3. Data Quarantine and Standardization

Records with invalid dates or missing unit prices were excluded from the accepted dataset and saved separately.

Each quarantined record was assigned a reason explaining its exclusion.

Category labels were standardized by trimming surrounding whitespace and applying consistent capitalization.

### 4. Revenue Calculation

Revenue was calculated for non-returned transactions using:

`Revenue = Quantity × Unit Price`

Returned transactions were excluded from revenue calculations, and their revenue values were
