
import pandas as pd
from pathlib import Path
import shutil

# ----------------------------------
# PROJECT PATHS
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent

INPUT_FILE = BASE_DIR / "input" / "practice-data.csv"

WORKING_DIR = BASE_DIR / "working"

WORKING_FILE = WORKING_DIR / "initial_working_copy.csv"


# ----------------------------------
# STEP 1: CHECK INPUT FILE
# ----------------------------------

if not INPUT_FILE.exists():
    raise FileNotFoundError("Practice data file not found!")

print("Input file found successfully.")


# ----------------------------------
# STEP 2: CREATE WORKING FOLDER
# ----------------------------------

WORKING_DIR.mkdir(parents=True, exist_ok=True)


# ----------------------------------
# STEP 3: CREATE INITIAL WORKING COPY
# ----------------------------------

shutil.copy2(INPUT_FILE, WORKING_FILE)

print("Initial working copy created.")


# ----------------------------------
# STEP 4: VERIFY ORIGINAL AND COPY
# ----------------------------------

original_df = pd.read_csv(INPUT_FILE)

working_df = pd.read_csv(WORKING_FILE)

print("\n========== WORKING COPY VERIFICATION ==========")

print("Original records:", len(original_df))

print("Working copy records:", len(working_df))

print("Original columns:", original_df.columns.tolist())

print("Working columns:", working_df.columns.tolist())

if original_df.equals(working_df):

    print("\nSUCCESS: Working copy matches original input.")

else:

    raise ValueError("Working copy does not match original input!")


print("\nInitial working copy is ready.")


# ----------------------------------
# STEP 5: CONVERT DATE COLUMN
# ----------------------------------

working_df["date"] = pd.to_datetime(
    working_df["date"],
    format="%Y-%m-%d",
    errors="raise"
)

print("\nDate column converted successfully.")


# ----------------------------------
# STEP 6: SORT BY SKU AND DATE
# ----------------------------------

sorted_df = working_df.sort_values(
    by=["sku", "date"],
    ascending=[True, True]
).reset_index(drop=True)


# ----------------------------------
# STEP 7: VERIFY SORTING
# ----------------------------------

print("\n========== SORTED TIME SERIES ==========")

print(sorted_df.head(15).to_string(index=False))


# ----------------------------------
# STEP 8: CHECK SORTING CORRECTNESS
# ----------------------------------

expected_df = sorted_df.sort_values(
    by=["sku", "date"]
).reset_index(drop=True)

if sorted_df.equals(expected_df):

    print("\nSUCCESS: Data sorted by SKU and date.")

else:

    raise ValueError("Sorting verification failed!")


# ----------------------------------
# STEP 10: DETECT MISSING DATES
# ----------------------------------

print("\n========== GAP DETECTION ==========")

gap_records = []

# Check each SKU separately
for sku, group in sorted_df.groupby("sku"):

    group = group.sort_values("date").reset_index(drop=True)

    # Compare each date with previous date
    for i in range(1, len(group)):

        previous_date = group.loc[i - 1, "date"]

        current_date = group.loc[i, "date"]

        difference = (current_date - previous_date).days

        # If difference is greater than 1, dates are missing
        if difference > 1:

            missing_dates = pd.date_range(
                start=previous_date + pd.Timedelta(days=1),
                end=current_date - pd.Timedelta(days=1),
                freq="D"
            )

            for missing_date in missing_dates:

                gap_records.append({
                    "sku": sku,
                    "previous_date": previous_date.strftime("%Y-%m-%d"),
                    "next_date": current_date.strftime("%Y-%m-%d"),
                    "missing_date": missing_date.strftime("%Y-%m-%d")
                })


# ----------------------------------
# STEP 11: DISPLAY GAP RESULTS
# ----------------------------------

gap_df = pd.DataFrame(
    gap_records,
    columns=[
        "sku",
        "previous_date",
        "next_date",
        "missing_date"
    ]
)

if gap_df.empty:

    print("No missing dates detected.")

else:

    print("Missing dates detected:")

    print(gap_df.to_string(index=False))


print("\nTotal missing dates:", len(gap_df))


# ----------------------------------
# STEP 12: SAVE GAP REPORT
# ----------------------------------

OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

GAP_REPORT = OUTPUT_DIR / "gap_report.csv"

gap_df.to_csv(GAP_REPORT, index=False)

print("\nGap report saved:", GAP_REPORT)



# ----------------------------------
# STEP 9: SAVE SORTED WORKING DATA
# ----------------------------------

sorted_df.to_csv(
    WORKING_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("\nSorted working data saved successfully.")

# STEP 13: CHECK DUPLICATE SKU-DATE RECORDS

print("\n========== SKU-DATE DUPLICATE CHECK ==========")

duplicate_records = sorted_df[
    sorted_df.duplicated(
        subset=["sku", "date"],
        keep=False
    )
]

if duplicate_records.empty:
    print("SUCCESS: No duplicate SKU-date combinations found.")
else:
    print("Duplicate SKU-date combinations detected:")
    print(duplicate_records.to_string(index=False))

print("Total duplicate records:", len(duplicate_records))

# STEP 14: DATA CONSTRAINT VALIDATION

print("\n========== DATA CONSTRAINT VALIDATION ==========")

# Check missing values
missing_values = sorted_df.isnull().sum()

print("\nMissing values:")
print(missing_values)

# Check negative units
negative_units = sorted_df[sorted_df["units"] < 0]

print("\nNegative units:", len(negative_units))

# Check invalid promotion values
invalid_promotion = sorted_df[
    ~sorted_df["promotion"].isin([0, 1])
]

print("Invalid promotion values:", len(invalid_promotion))

# Final validation status
if (
    missing_values.sum() == 0
    and negative_units.empty
    and invalid_promotion.empty
):
    print("\nSUCCESS: All data constraints passed.")
else:
    print("\nWARNING: Data constraint violations detected.")

# STEP 15: CREATE CLEAN TIME SERIES

print("\n========== CREATE CLEAN TIME SERIES ==========")

# Create output folder
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Create final clean dataset
clean_df = sorted_df.copy()

# Save clean dataset
CLEAN_FILE = OUTPUT_DIR / "clean_series.csv"

clean_df.to_csv(
    CLEAN_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("Clean time series created successfully.")
print("Total records:", len(clean_df))
print("Total SKUs:", clean_df["sku"].nunique())


# Verify saved file
saved_df = pd.read_csv(CLEAN_FILE)

if len(saved_df) == len(sorted_df):
    print("SUCCESS: Clean series verification passed.")
else:
    raise ValueError("Clean series verification failed!")