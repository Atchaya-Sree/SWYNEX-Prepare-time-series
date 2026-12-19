import pandas as pd

try:
    df=pd.read_csv("test_data/empty_data.csv")

    if df.empty:
        print("TO2 Result: PASS")
        print("Empty data detected succesfully")

    else:
          print("T02 RESULT: FAIL")
          print("Dataset is not empty.")

except pd.errors.EmptyDataError:
      print("T02 RESULT: PASS")
      print("Empty CSV file detected successfully.")

except FileNotFoundError:
    print("T02 RESULT: FAIL")
    print("Input file not found.")

