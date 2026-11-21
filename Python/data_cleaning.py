import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "Dataset" / "train.csv"

OUTPUT_PATH = BASE_DIR / "Dataset" / "cleaned_train.csv"

df = pd.read_csv(DATASET_PATH)

initial_rows = len(df)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.dropna(subset=["date", "store", "item", "sales"])

df = df.drop_duplicates()

df["store"] = df["store"].astype("int64")
df["item"] = df["item"].astype("int64")
df["sales"] = df["sales"].astype("int64")

df = df.sort_values(
    by=["date", "store", "item"]
).reset_index(drop=True)

df.to_csv(OUTPUT_PATH, index=False)

print("\nDATA CLEANING COMPLETED")

print("Original Records:", initial_rows)
print("Cleaned Records:", len(df))
print("Removed Records:", initial_rows - len(df))

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nDATA TYPES")
print(df.dtypes)

print("\nCLEANED DATASET SAVED")
print(OUTPUT_PATH)