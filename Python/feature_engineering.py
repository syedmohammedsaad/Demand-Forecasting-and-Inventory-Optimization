import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Dataset" / "cleaned_train.csv"
OUTPUT_PATH = BASE_DIR / "Dataset" / "featured_train.csv"

df = pd.read_csv(DATASET_PATH, parse_dates=["date"])

df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.dayofweek
df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)
df["quarter"] = df["date"].dt.quarter
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

df = df.sort_values(["store", "item", "date"])

df["lag_1"] = df.groupby(
    ["store", "item"]
)["sales"].shift(1)

df["lag_7"] = df.groupby(
    ["store", "item"]
)["sales"].shift(7)

df["lag_30"] = df.groupby(
    ["store", "item"]
)["sales"].shift(30)

df["rolling_mean_7"] = df.groupby(
    ["store", "item"]
)["sales"].transform(
    lambda x: x.shift(1).rolling(7).mean()
)

df["rolling_mean_30"] = df.groupby(
    ["store", "item"]
)["sales"].transform(
    lambda x: x.shift(1).rolling(30).mean()
)

df.to_csv(OUTPUT_PATH, index=False)

print("FEATURE ENGINEERING COMPLETED")
print("Total Records:", len(df))
print("Total Features:", len(df.columns))
print("Generated Columns:")
print(df.columns.tolist())
print("Saved to:", OUTPUT_PATH)
