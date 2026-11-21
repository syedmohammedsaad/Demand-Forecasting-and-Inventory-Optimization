import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text, URL
from getpass import getpass

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "Dataset" / "train.csv"

df = pd.read_csv(DATASET_PATH)
df["date"] = pd.to_datetime(df["date"]).dt.date

username = input("MySQL Username: ")
password = getpass("MySQL Password: ")

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=username,
    password=password,
    host="localhost",
    port=3306,
    database="demand_forecasting"
)

engine = create_engine(connection_url)

with engine.begin() as connection:
    connection.execute(text("DELETE FROM sales"))

sales = df.rename(columns={
    "date": "Sale_Date",
    "item": "Product_ID",
    "store": "Store_ID",
    "sales": "Quantity"
})

sales["Revenue"] = None

sales = sales[
    ["Sale_Date", "Product_ID", "Store_ID", "Quantity", "Revenue"]
]

sales.to_sql(
    "sales",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=5000,
    method="multi"
)

with engine.connect() as connection:
    result = connection.execute(
        text("SELECT COUNT(*) FROM sales")
    ).scalar()

    print("\nDATA LOADING COMPLETED")
    print("Total Sales Records:", result)

engine.dispose()