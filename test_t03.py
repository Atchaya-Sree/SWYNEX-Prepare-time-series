
import pandas as pd

# Step 1: Read invalid test dataset
df = pd.read_csv("test_data/invalid_data.csv")

print("========== T03 CONSTRAINT VALIDATION ==========")
print("\nDataset:")
print(df)

# Step 2: Check negative units
negative_units = df[df["units"] < 0]

print("\nNegative units found:")
print(negative_units)

# Step 3: Check invalid promotion values
invalid_promotion = df[~df["promotion"].isin([0, 1])]

print("\nInvalid promotion values found:")
print(invalid_promotion)

# Step 4: Count constraint violations
negative_count = len(negative_units)
promotion_count = len(invalid_promotion)

print("\n========== VALIDATION SUMMARY ==========")
print("Negative units count:", negative_count)
print("Invalid promotion count:", promotion_count)

# Step 5: Decide test result
if negative_count > 0 and promotion_count > 0:
    print("\nT03 RESULT: PASS")
    print("Both constraint violations detected successfully.")

else:
    print("\nT03 RESULT: FAIL")
    print("Expected constraint violations were not detected.")
