# Prepare Time Series – Demand Forecasting

## 1. Project Overview

This project prepares a fictional demand dataset for time series analysis and demand forecasting.

The main objective is to:
- Inspect the original dataset.
- Create and preserve an initial working copy.
- Sort records by SKU and date.
- Detect missing dates separately for each SKU.
- Check duplicate SKU-date combinations.
- Validate data constraints.
- Generate a clean time series dataset.

No future demand values are used to fill missing dates or estimate missing demand.

## 2. Input Files

- `practice-data.csv` – Original demand dataset containing 160 records and 4 fields.
- `data-dictionary.csv` – Definitions and meanings of input fields.
- `validation-template.csv` – Template for recording validation test results.

## 3. Tools Used

- Python
- Pandas
- pathlib
- shutil
- Visual Studio Code

## 4. Initial Dataset Observations

- Total records: 160
- Total columns: 4
- Unique SKUs: 3
- Date range: 2026-01-01 to 2026-02-23
- Missing values: 0
- Exact duplicate rows: 0

## 5. Initial Assumptions

1. The supplied practice dataset is fictional.
2. SKU identifiers must be preserved as text.
3. The date field represents the observation date.
4. Units represent fictional demand quantities.
5. Promotion values must be preserved without silent modification.
6. Original input files must remain unchanged.
7. Missing dates are checked separately for each SKU.
8. No future observations are used to fill missing demand values.
9. A missing date does not automatically mean that demand was zero.
10. The expected date frequency for gap detection is daily.
11. Valid units must be non-negative.
12. Valid promotion values are 0 and 1.

## 6. Data Preparation Steps

### Step 1: Dataset Inspection

Inspected the input dataset to understand its structure, column names, data types, missing values and duplicate records.

### Step 2: Initial Working Copy

Created a separate working copy of the original dataset using Python's `shutil` module.

Verified that the original and working copies contained the same records and columns.

### Step 3: Date Conversion and Sorting

Converted the date column into datetime format using Pandas.

Sorted the dataset by:
- SKU
- Date

### Step 4: Missing Date Detection

Grouped the records by SKU and compared consecutive dates to identify missing calendar dates.

Result: No missing dates detected in the supplied dataset.

### Step 5: Duplicate SKU-Date Validation

Checked for duplicate combinations of SKU and date.

Result: 0 duplicate SKU-date records.

### Step 6: Data Constraint Validation

Checked the following conditions:

- Missing values.
- Negative units.
- Invalid promotion values.

Result:
- Missing values: 0
- Negative units: 0
- Invalid promotion values: 0

### Step 7: Clean Series Generation

Created the cleaned dataset and saved it as:

`output/clean_series.csv`

Total records: 160.

The cleaned output was reloaded and its record count was verified.

## 7. Validation Testing

Three validation scenarios were executed.

| Test ID | Test Scenario | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Missing or empty input | PASS |
| T03 | Constraint violation | PASS |

### T01 – Normal Input

Verified the normal dataset containing 160 records.

Checked for missing values, duplicate SKU-date combinations, negative units and invalid promotion values.

All checks passed.

### T02 – Missing or Empty Input

Tested an empty CSV file.

The program successfully detected the empty file using Pandas error handling.

### T03 – Constraint Violation

Tested a separate dataset containing intentionally invalid values.

Detected:
- 1 negative units record.
- 1 invalid promotion record.

Both constraint violations were successfully identified.

Detailed results are recorded in `validation/validation-results.csv`.

## 8. Output Files

- `initial_working_copy.csv` – Initial working copy of the original dataset.
- `clean_series.csv` – Prepared and sorted time series dataset.
- `gap_report.csv` – Report of detected date gaps.
- `validation-results.csv` – Results of the three validation tests.

## 9. Limitations

- The project uses fictional practice data.
- No demand forecasting model is developed in this preparation stage.
- Missing demand values are not automatically imputed.
- Gap detection assumes daily date frequency.
- The current dataset contains no missing dates, so the gap report does not demonstrate a positive missing-date case.

## 10. Reproducibility and Execution

### Environment Setup

Create and activate a Python virtual environment.

Install the required library:

`python -m pip install pandas`

### Execute the Preparation Script

`python prepare_time_series.py`

### Execute Validation Tests

`python test_t01.py`

`python test_t02.py`

`python test_t03.py`

The generated files are stored in the working, output and validation folders.

## 11. Conclusion

The fictional demand dataset was inspected, sorted by SKU and date, checked for missing dates and duplicate SKU-date combinations, and validated against the defined data constraints.

A clean time series dataset containing 160 records was successfully generated.

All three validation scenarios were executed successfully.