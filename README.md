# SWYNEX Retail Sales Data Cleaning & Preparation

A reproducible data-cleaning project using **Python and pandas** to inspect, clean, validate, and prepare a synthetic retail sales dataset for analysis.

## Project Overview

This project demonstrates a structured data-cleaning workflow using a deliberately imperfect retail sales dataset. The objective was to improve data quality while preserving the original source data, documenting cleaning decisions, and validating the resulting records.

The workflow covers data inspection, exact duplicate removal, date validation, missing-value handling, category standardisation, revenue calculation, and quality checks.

**Dataset:** Synthetic retail sales practice data  
**Original size:** 525 records × 8 columns  
**Environment:** Local Python environment

## Project Highlights

- Audited the raw dataset to identify missing values, invalid dates, duplicate records, and inconsistent category labels.
- Removed exact duplicate rows while retaining the first occurrence.
- Quarantined records with invalid dates or missing unit prices instead of silently deleting or guessing values.
- Standardised category labels by trimming whitespace and normalising capitalisation.
- Calculated revenue for valid, non-returned transactions.
- Maintained separate raw, processed, and quarantined datasets.
- Created validation scripts and a quality log to document results.

## Key Results

| Data quality measure | Result |
|---|---:|
| Original records | 525 |
| Exact duplicate copies removed | 25 |
| Records after deduplication | 500 |
| Quarantined records | 17 |
| Accepted records | 483 |
| Non-returned transactions | 444 |
| Returned transactions | 39 |
| Total calculated revenue | 699,180.00 |
| Final validation checks | 10/10 passed |

### Record Reconciliation

The cleaning workflow accounts for every original record:

**525 original records = 25 duplicate copies + 17 quarantined records + 483 accepted records**

The reconciliation confirms that records were accounted for throughout the process.

### Revenue Calculation

Revenue was calculated only for valid, non-returned transactions:

`Revenue = Quantity × Unit Price`

- Calculated transactions: 444
- Total revenue: 699,180.00
- Average revenue per non-returned transaction: 1,574.73

Returned transactions were retained in the accepted dataset, but their revenue values were left blank.

## Technology Stack

| Tool | Purpose |
|---|---|
| Python 3 | Data processing and validation |
| pandas | Data inspection, transformation, and cleaning |
| NumPy | Numerical operations |
| openpyxl | Reading the Excel data dictionary |
| Git & GitHub | Version control and project hosting |

## Data Cleaning Workflow

1. **Data inspection:** Loaded the original CSV as text and examined its dimensions, missing values, duplicate rows, data types, and category inconsistencies.
2. **Duplicate removal:** Identified exact duplicates across all original columns and retained the first occurrence.
3. **Data validation:** Parsed dates strictly and identified records with invalid dates or missing unit prices.
4. **Quarantine handling:** Separated invalid records into a quarantine file and documented the reason for each exclusion.
5. **Standardisation:** Trimmed category whitespace and normalised category capitalisation.
6. **Revenue calculation:** Converted relevant fields to numeric types and calculated revenue for non-returned transactions.
7. **Final validation:** Checked record counts, duplicate removal, missing values, date validity, category consistency, and revenue calculations.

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
│       ├── retail-sales-accepted.csv
│       ├── retail-sales-clean.csv
│       ├── retail-sales-deduplicated.csv
│       └── retail-sales-quarantine.csv
│
├── reports/
│   ├── quality-log.txt
│   └── validation-template.csv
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
├── .gitignore
├── README.md
└── requirements.txt
```

## Validation and Testing

Three test scenarios were documented:

| Test | Scenario | Result |
|---|---|---|
| T01 | Normal dataset processing | PASS |
| T02 | Missing or empty input file | PASS |
| T03 | Simulated negative-quantity constraint violation | PASS |

The normal processing workflow passed all **10 final data-quality checks**.

T02 and T03 were executed as standalone validation tests rather than full pipeline integration tests. The negative-quantity test uses an additional simulated constraint; it is not a constraint specified in the supplied data dictionary.

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/Prova12345-byte/swynex-retail-cleaning.git
cd swynex-retail-cleaning
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Execute the cleaning workflow

Run these commands from the project root:

```bash
python .\src\inspect_data.py
python .\src\remove_duplicates.py
python .\src\quarantine_records.py
python .\src\calculate_revenue.py
python .\src\verify_clean_data.py
```

### 5. Run the validation tests

```bash
python .\src\test_input_validation.py
python .\src\test_constraint_violation.py
```

Processed datasets and validation reports are saved in their respective project directories.

## Assumptions and Limitations

- The dataset contains fictional practice records and is not intended to represent real customer transactions.
- Exact duplicates are identified by matching all original fields; matching values or transaction amounts alone do not establish duplication.
- Records with invalid dates or missing unit prices are quarantined rather than imputed.
- Category labels are standardised using trimming and title-case conversion.
- Returned transactions are retained but excluded from the revenue calculation.
- Revenue is not the same as profit; costs, operating expenses, and other financial adjustments are not included.
- The negative-quantity constraint is an additional simulated validation assumption.

## Project Outcome

This project demonstrates a reproducible approach to data cleaning, data-quality validation, exception handling, and transaction-level revenue calculation. It also establishes an auditable workflow in which the original data remains unchanged and every exclusion is accounted for.

**Repository:** https://github.com/Prova12345-byte/swynex-retail-cleaning
