import pandas as pd
import numpy as np
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "Dataset" / "train.csv"

df = pd.read_csv(DATASET_PATH)

print("\nDATASET PREVIEW")
print(df.head())

print("\nLAST FIVE RECORDS")
print(df.tail())

print("\nDATASET DIMENSIONS")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\nCOLUMN NAMES")
print(df.columns.tolist())

print("\nDATASET INFORMATION")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nUNIQUE STORES:", df["store"].nunique())
print("UNIQUE PRODUCTS:", df["item"].nunique())

df["date"] = pd.to_datetime(df["date"])

print("\nDATE RANGE")
print("Start Date:", df["date"].min())
print("End Date:", df["date"].max())
