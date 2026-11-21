import pandas as pd
import numpy as np
import joblib

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

TRAIN_PATH = BASE_DIR / "Dataset" / "cleaned_train.csv"
TEST_PATH = BASE_DIR / "Dataset" / "test.csv"

MODEL_PATH = BASE_DIR / "Dataset" / "best_demand_model.pkl"
FEATURE_PATH = BASE_DIR / "Dataset" / "model_features.pkl"

OUTPUT_PATH = BASE_DIR / "Dataset" / "submission.csv"
FORECAST_PATH = BASE_DIR / "Dataset" / "forecast_results.csv"


print("\nLOADING DATA")

train = pd.read_csv(
    TRAIN_PATH,
    parse_dates=["date"]
)

test = pd.read_csv(
    TEST_PATH,
    parse_dates=["date"]
)

model = joblib.load(MODEL_PATH)
features = joblib.load(FEATURE_PATH)


original_test = test.copy()

train = train.sort_values(
    ["store", "item", "date"]
).reset_index(drop=True)


print("Training Records:", len(train))
print("Testing Records:", len(test))


history = {}

for (store, item), group in train.groupby(
    ["store", "item"]
):

    history[(int(store), int(item))] = (
        group["sales"].astype(float).tolist()
    )


predictions = np.zeros(len(test), dtype=float)

test = test.sort_values(
    ["date", "store", "item"]
).reset_index(drop=True)


print("\nSTARTING THREE-MONTH FORECASTING")


for date, daily_data in test.groupby(
    "date", sort=True
):

    feature_rows = []
    keys = []
    row_indices = []

    for idx, row in daily_data.iterrows():

        store = int(row["store"])
        item = int(row["item"])

        key = (store, item)

        sales_history = history[key]

        if len(sales_history) < 30:
            raise ValueError(
                f"Insufficient history for Store {store}, Item {item}"
            )

        feature_row = {

            "store": store,

            "item": item,

            "year": date.year,

            "month": date.month,

            "day": date.day,

            "day_of_week": date.dayofweek,

            "week_of_year": int(
                date.isocalendar().week
            ),

            "quarter": date.quarter,

            "is_weekend": int(
                date.dayofweek >= 5
            ),

            "lag_1": sales_history[-1],

            "lag_7": sales_history[-7],

            "lag_30": sales_history[-30],

            "rolling_mean_7": np.mean(
                sales_history[-7:]
            ),

            "rolling_mean_30": np.mean(
                sales_history[-30:]
            )

        }

        feature_rows.append(feature_row)

        keys.append(key)

        row_indices.append(idx)


    X_future = pd.DataFrame(
        feature_rows
    )[features]


    daily_predictions = model.predict(
        X_future
    )

    daily_predictions = np.maximum(
        daily_predictions,
        0
    )


    for idx, key, prediction in zip(
        row_indices,
        keys,
        daily_predictions
    ):

        predictions[idx] = prediction

        history[key].append(
            float(prediction)
        )


    if date.day == 1:

        print(
            "Forecasting:",
            date.strftime("%B %Y")
        )


test["predicted_sales"] = predictions

test["predicted_sales"] = (
    test["predicted_sales"].round(2)
)


forecast_results = test[
    [
        "id",
        "date",
        "store",
        "item",
        "predicted_sales"
    ]
].copy()


forecast_results = forecast_results.sort_values(
    "id"
).reset_index(drop=True)


submission = forecast_results[
    ["id", "predicted_sales"]
].copy()

submission.columns = [
    "id",
    "sales"
]


print("\nVALIDATING FORECASTS")


if submission["sales"].isnull().any():
    raise ValueError("Missing predictions found.")

if (submission["sales"] < 0).any():
    raise ValueError("Negative predictions found.")

if submission["id"].duplicated().any():
    raise ValueError("Duplicate IDs found.")

if len(submission) != len(original_test):
    raise ValueError("Prediction record count mismatch.")

if not submission["id"].equals(
    original_test["id"].reset_index(drop=True)
):
    raise ValueError("Prediction IDs do not match original test order.")


submission.to_csv(
    OUTPUT_PATH,
    index=False
)

forecast_results.to_csv(
    FORECAST_PATH,
    index=False
)


print("\nFORECASTING COMPLETED")

print("Total Predictions:", len(submission))

print("First Forecast Date:", test["date"].min())

print("Last Forecast Date:", test["date"].max())

print(
    "Average Predicted Sales:",
    round(submission["sales"].mean(), 2)
)

print(
    "Total Predicted Units:",
    round(submission["sales"].sum(), 2)
)

print("\nFILES SAVED SUCCESSFULLY")

print("Submission File:", OUTPUT_PATH)

print("Detailed Forecast:", FORECAST_PATH)

print("\nALL FORECAST VALIDATIONS PASSED")
