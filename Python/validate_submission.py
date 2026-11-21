import pandas as pd
from pathlib import Path

# ------------------------------------------------
# 1. SET PROJECT PATH
# ------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

FORECAST_FILE = BASE_DIR / "Dataset" / "forecast_results.csv"

# ------------------------------------------------
# 2. CHECK FILE EXISTENCE
# ------------------------------------------------

print("\n======================================")
print("       FORECAST OUTPUT VALIDATION")
print("======================================")

if not FORECAST_FILE.exists():
    print("\nERROR: Forecast file not found!")
    print("Expected location:", FORECAST_FILE)
    raise SystemExit(1)

# ------------------------------------------------
# 3. LOAD FORECAST DATA
# ------------------------------------------------

df = pd.read_csv(FORECAST_FILE)

# ------------------------------------------------
# 4. BASIC VALIDATION
# ------------------------------------------------

print("\n1. DATASET INFORMATION")
print("--------------------------------------")

print("Total Records:", len(df))
print("Columns:", list(df.columns))

required_columns = [
    "id",
    "date",
    "store",
    "item",
    "predicted_sales"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    print("\nMissing Columns:", missing_columns)
    raise SystemExit(1)

# ------------------------------------------------
# 5. RECORD VALIDATION
# ------------------------------------------------

print("\n2. RECORD VALIDATION")
print("--------------------------------------")

print("Expected Records: 45000")
print("Actual Records:", len(df))

record_check = len(df) == 45000

print("Record Count:", "PASS" if record_check else "FAIL")

# ------------------------------------------------
# 6. DATE VALIDATION
# ------------------------------------------------

df["date"] = pd.to_datetime(df["date"], errors="coerce")

print("\n3. DATE VALIDATION")
print("--------------------------------------")

print("Start Date:", df["date"].min())
print("End Date:", df["date"].max())

date_check = (
    df["date"].min() == pd.Timestamp("2018-01-01")
    and df["date"].max() == pd.Timestamp("2018-03-31")
)

print("Date Range:", "PASS" if date_check else "FAIL")

# ------------------------------------------------
# 7. STORE AND PRODUCT VALIDATION
# ------------------------------------------------

print("\n4. STORE AND PRODUCT VALIDATION")
print("--------------------------------------")

print("Total Stores:", df["store"].nunique())
print("Total Products:", df["item"].nunique())

store_check = df["store"].nunique() == 10
product_check = df["item"].nunique() == 50

print("Store Validation:", "PASS" if store_check else "FAIL")
print("Product Validation:", "PASS" if product_check else "FAIL")

# ------------------------------------------------
# 8. MISSING VALUE VALIDATION
# ------------------------------------------------

print("\n5. MISSING VALUE VALIDATION")
print("--------------------------------------")

print(df[required_columns].isnull().sum())

missing_check = df[required_columns].isnull().sum().sum() == 0

print("Missing Values:", "PASS" if missing_check else "FAIL")

# ------------------------------------------------
# 9. DUPLICATE VALIDATION
# ------------------------------------------------

print("\n6. DUPLICATE VALIDATION")
print("--------------------------------------")

duplicate_ids = df["id"].duplicated().sum()

print("Duplicate IDs:", duplicate_ids)

duplicate_check = duplicate_ids == 0

print("Duplicate ID Check:", "PASS" if duplicate_check else "FAIL")

# ------------------------------------------------
# 10. PREDICTION VALIDATION
# ------------------------------------------------

print("\n7. PREDICTION VALIDATION")
print("--------------------------------------")

print("Minimum Predicted Sales:", df["predicted_sales"].min())
print("Maximum Predicted Sales:", df["predicted_sales"].max())

negative_check = (df["predicted_sales"] < 0).sum() == 0

print("Negative Predictions:", "PASS" if negative_check else "FAIL")

print("Total Predicted Units:", round(df["predicted_sales"].sum(), 2))
print("Average Predicted Sales:", round(df["predicted_sales"].mean(), 2))

# ------------------------------------------------
# 11. FINAL VALIDATION RESULT
# ------------------------------------------------

checks = [
    record_check,
    date_check,
    store_check,
    product_check,
    missing_check,
    duplicate_check,
    negative_check
]

print("\n======================================")
print("          FINAL VALIDATION")
print("======================================")

if all(checks):
    print("\nRESULT: ALL VALIDATION CHECKS PASSED")
else:
    print("\nRESULT: SOME VALIDATION CHECKS FAILED")

print("\n======================================")
