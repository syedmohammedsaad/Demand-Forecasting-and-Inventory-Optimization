import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_PATH = BASE_DIR / "Dataset" / "cleaned_train.csv"

df = pd.read_csv(DATASET_PATH, parse_dates=["date"])

sns.set_theme(style="whitegrid")

monthly_sales = df.groupby(
    df["date"].dt.to_period("M")
)["sales"].sum()

plt.figure(figsize=(14, 6))
monthly_sales.plot()

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Units Sold")
plt.tight_layout()
plt.savefig(BASE_DIR / "Images" / "monthly_sales_trend.png")
plt.show()


yearly_sales = df.groupby(
    df["date"].dt.year
)["sales"].sum()

plt.figure(figsize=(10, 5))
yearly_sales.plot(kind="bar")

plt.title("Yearly Sales Trend")
plt.xlabel("Year")
plt.ylabel("Total Units Sold")
plt.tight_layout()
plt.savefig(BASE_DIR / "Images" / "yearly_sales_trend.png")
plt.show()


product_sales = df.groupby("item")["sales"].sum().sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=product_sales.values, y=product_sales.index)

plt.title("Top 10 Best-Selling Products")
plt.xlabel("Total Units Sold")
plt.ylabel("Product ID")
plt.tight_layout()
plt.savefig(BASE_DIR / "Images" / "top_products.png")
plt.show()


store_sales = df.groupby("store")["sales"].sum().sort_values(
    ascending=False
)

plt.figure(figsize=(10, 5))
sns.barplot(x=store_sales.index, y=store_sales.values)

plt.title("Store-wise Sales Performance")
plt.xlabel("Store ID")
plt.ylabel("Total Units Sold")
plt.tight_layout()
plt.savefig(BASE_DIR / "Images" / "store_sales.png")
plt.show()


plt.figure(figsize=(10, 5))
sns.histplot(df["sales"], bins=30, kde=True)

plt.title("Sales Distribution")
plt.xlabel("Units Sold")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig(BASE_DIR / "Images" / "sales_distribution.png")
plt.show()

print("EDA COMPLETED")
print("Visualizations saved in Images folder.")