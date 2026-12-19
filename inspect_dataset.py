
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Input file paths
practice_file = BASE_DIR / "input" / "practice-data.csv"
dictionary_file = BASE_DIR / "input" / "data-dictionary.csv"
validation_file = BASE_DIR / "validation" / "validation-template.csv"

print("=" * 60)
print("PRACTICE DATASET INSPECTION")
print("=" * 60)

# Check whether files exist
for file in [practice_file, dictionary_file, validation_file]:
    print(f"{file.name}: {'Found' if file.exists() else 'NOT FOUND'}")

# Read practice data
df = pd.read_csv(practice_file)

print("\n1. DATASET SHAPE")
print(df.shape)

print("\n2. COLUMN NAMES")
print(df.columns.tolist())

print("\n3. FIRST 10 RECORDS")
print(df.head(10))

print("\n4. DATA TYPES")
print(df.dtypes)

print("\n5. MISSING VALUES")
print(df.isnull().sum())

print("\n6. DUPLICATE RECORDS")
print(df.duplicated().sum())

print("\n7. UNIQUE SKU VALUES")
print(df["sku"].nunique())

print("\n8. DATE INFORMATION")
print("Earliest date:", df["date"].min())
print("Latest date:", df["date"].max())

# Inspect data dictionary
dictionary = pd.read_csv(dictionary_file)

print("\n9. DATA DICTIONARY")
print(dictionary.to_string(index=False))

# Inspect validation template
validation = pd.read_csv(validation_file)

print("\n10. VALIDATION TEMPLATE")
print(validation.to_string(index=False))

print("\nINSPECTION COMPLETED")
