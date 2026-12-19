import pandas as pd

df= pd.read_csv("output/clean_series.csv")
print("First Four columns are",df.columns)

missing_values=df.isnull().sum().sum()
print("Missing Values:",missing_values)

duplicates = df.duplicated(subset=["sku", "date"]).sum()
print("Duplicate SKU-date records:", duplicates)

negative_units=(df["units"]<0).sum()
print("Negative Units:",negative_units)

invalid_promotion=(~df["promotion"].isin([0,1])).sum()
print("Invalid Promotion",invalid_promotion)

if(len(df)==160
   and missing_values==0
   and duplicates==0
   and negative_units==0
   and invalid_promotion==0):
         print("Test cases passed")

else:
        print("Test cases are not passed")