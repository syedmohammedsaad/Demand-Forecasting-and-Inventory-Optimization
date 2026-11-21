import pandas as pd
import numpy as np
import joblib

from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

from xgboost import XGBRegressor


BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Dataset" / "cleaned_train.csv"

OUTPUT_PATH = BASE_DIR / "Dataset" / "model_comparison.csv"

MODEL_PATH = BASE_DIR / "Dataset" / "best_demand_model.pkl"

FEATURE_PATH = BASE_DIR / "Dataset" / "model_features.pkl"


df = pd.read_csv(DATASET_PATH, parse_dates=["date"])

df = df.sort_values(
    ["store", "item", "date"]
).reset_index(drop=True)


df["year"] = df["date"].dt.year
df["month"] = df["date"].dt.month
df["day"] = df["date"].dt.day
df["day_of_week"] = df["date"].dt.day_of_week
df["week_of_year"] = df["date"].dt.isocalendar().week.astype(int)
df["quarter"] = df["date"].dt.quarter

df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)


grouped = df.groupby(
    ["store", "item"]
)["sales"]


df["lag_1"] = grouped.shift(1)
df["lag_7"] = grouped.shift(7)
df["lag_30"] = grouped.shift(30)


df["rolling_mean_7"] = grouped.transform(
    lambda x: x.shift(1).rolling(7).mean()
)

df["rolling_mean_30"] = grouped.transform(
    lambda x: x.shift(1).rolling(30).mean()
)


df = df.dropna().reset_index(drop=True)


features = [
    "store",
    "item",
    "year",
    "month",
    "day",
    "day_of_week",
    "week_of_year",
    "quarter",
    "is_weekend",
    "lag_1",
    "lag_7",
    "lag_30",
    "rolling_mean_7",
    "rolling_mean_30"
]


X = df[features]
y = df["sales"]


split_date = pd.Timestamp("2017-01-01")

train_mask = df["date"] < split_date
test_mask = df["date"] >= split_date


X_train = X.loc[train_mask]
X_test = X.loc[test_mask]

y_train = y.loc[train_mask]
y_test = y.loc[test_mask]


print("\nDATASET INFORMATION")

print("Training Records:", len(X_train))
print("Testing Records:", len(X_test))
print("Total Features:", len(features))


models = {

    "Linear Regression": LinearRegression(),

    "Random Forest": RandomForestRegressor(
        n_estimators=100,
        max_depth=12,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    ),

    "XGBoost": XGBRegressor(
        n_estimators=300,
        max_depth=6,
        learning_rate=0.05,
        subsample=0.8,
        colsample_bytree=0.8,
        objective="reg:squarederror",
        random_state=42,
        n_jobs=-1
    )

}


results = []

trained_models = {}


for name, model in models.items():

    print(f"\nTraining {name}...")

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    predictions = np.maximum(predictions, 0)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = np.sqrt(
        mean_squared_error(
            y_test,
            predictions
        )
    )

    wape = (
        np.abs(y_test - predictions).sum()
        / y_test.sum()
    ) * 100

    results.append({

        "Model": name,

        "MAE": round(mae, 2),

        "RMSE": round(rmse, 2),

        "WAPE": round(wape, 2)

    })

    trained_models[name] = model


results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="WAPE"
).reset_index(drop=True)


print("\nMODEL PERFORMANCE COMPARISON")

print(
    results_df.to_string(index=False)
)


results_df.to_csv(
    OUTPUT_PATH,
    index=False
)


best_model_name = results_df.iloc[0]["Model"]

best_model = trained_models[best_model_name]


print("\nBEST PERFORMING MODEL:", best_model_name)


joblib.dump(
    best_model,
    MODEL_PATH
)


joblib.dump(
    features,
    FEATURE_PATH
)


print("\nMODEL TRAINING COMPLETED")

print("Model comparison saved:", OUTPUT_PATH)

print("Best model saved:", MODEL_PATH)

print("Feature list saved:", FEATURE_PATH)
