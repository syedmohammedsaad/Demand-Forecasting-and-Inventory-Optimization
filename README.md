> **Recruiter quick view**  
> Retail demand analysis, feature engineering, forecasting experiments and inventory planning.  
> **Core stack:** Python · Pandas · scikit-learn · XGBoost · MySQL · Power BI  
> **Project type:** Portfolio / learning project. See the sections below for dataset provenance, implementation details, setup and limitations.  
> **Author:** Syed Mohammed Saad · [Portfolio](https://syedmohammedsaad.github.io) · [GitHub](https://github.com/syedmohammedsaad)

---

# Demand Forecasting and Inventory Optimization

## 1. Project Overview

Demand Forecasting and Inventory Optimization is a data analytics and machine learning project that analyzes historical retail sales data to understand sales patterns and forecast future product demand across multiple stores.

The project uses Python for data preprocessing, exploratory data analysis, feature engineering, and machine learning model development. MySQL is used for storing and analyzing sales data through SQL queries, while Power BI is used to create interactive dashboards for visualizing historical sales, product performance, store performance, demand forecasts, and model evaluation.

The main objective is to use historical sales patterns to generate demand forecasts that can support better inventory planning and business decision-making.

## 2. Business Problem

Retail businesses need to maintain sufficient stock to meet customer demand while avoiding excess inventory.

However, demand can vary depending on factors such as products, stores, weekdays, months, and seasonal patterns. Without proper demand analysis, businesses may face challenges such as:

- Overstocking products with lower demand.
- Understocking products with higher demand.
- Difficulty identifying seasonal sales patterns.
- Limited visibility into product-wise and store-wise performance.
- Challenges in planning future inventory requirements.

This project addresses these challenges by analyzing historical sales data and forecasting future demand.

## 3. Project Objectives

- Analyze historical retail sales data to identify demand patterns.
- Understand sales trends across different stores and products.
- Perform data cleaning and preprocessing.
- Conduct exploratory data analysis to identify important sales insights.
- Develop relevant features for demand forecasting.
- Train and compare multiple machine learning models.
- Generate future demand forecasts for individual stores and products.
- Store and analyze sales data using MySQL.
- Develop interactive Power BI dashboards.
- Present forecasting results and model performance through visual reports.

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing, analysis, feature engineering, and forecasting |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory data visualization |
| Scikit-learn | Machine learning and model evaluation |
| XGBoost | Demand forecasting model |
| MySQL | Data storage and SQL analysis |
| SQL | Sales trend analysis and data exploration |
| Power BI | Interactive dashboard development |
| Joblib | Saving trained machine learning models |
| Git | Version control |

## 5. Dataset Description

The project uses historical retail sales data containing daily sales information for multiple stores and products.

### Training Dataset

| Attribute | Details |
|---|---|
| File | train.csv |
| Total Records | 913,000 |
| Number of Stores | 10 |
| Number of Products | 50 |
| Historical Period | January 2013 – December 2017 |
| Target Variable | Sales |

**Columns:**

- `date` – Date of the sales transaction.
- `store` – Store identifier.
- `item` – Product identifier.
- `sales` – Number of units sold.

### Test Dataset

| Attribute | Details |
|---|---|
| File | test.csv |
| Total Records | 45,000 |
| Forecast Period | January 2018 – March 2018 |

The test dataset contains the store, product, and date combinations for which future sales predictions are generated.

**Note:** The dataset contains unit sales rather than monetary sales values. It does not include product prices, revenue, inventory levels, stockout information, or supplier lead times.

## 6. Project Workflow

The project follows the workflow below:

1. Data Collection
2. Data Inspection and Understanding
3. Data Cleaning and Preprocessing
4. Exploratory Data Analysis
5. SQL-Based Data Analysis
6. Feature Engineering
7. Machine Learning Model Training
8. Model Evaluation and Comparison
9. Future Demand Forecasting
10. Forecast Validation
11. Power BI Dashboard Development

## 7. Data Cleaning and Preprocessing

The historical sales dataset was inspected and prepared before performing analysis and model development.

The preprocessing activities included:

- Checking dataset structure and data types.
- Identifying missing values.
- Checking duplicate records.
- Converting date columns into the appropriate date format.
- Preparing the dataset for exploratory analysis and feature engineering.
- Saving the processed dataset for further use.

**Output:** `cleaned_train.csv`

## 8. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to understand historical sales behaviour and identify important patterns.

The analysis includes:

- Monthly Sales Trend
- Yearly Sales Trend
- Top Performing Products
- Store-Wise Sales Performance
- Sales Distribution

### EDA Visualizations

**1. Monthly Sales Trend**

![Monthly Sales Trend](Images/monthly_sales_trend.png)

**2. Yearly Sales Trend**

![Yearly Sales Trend](Images/yearly_sales_trend.png)

**3. Top Performing Products**

![Top Products](Images/top_products.png)

**4. Store-Wise Sales Performance**

![Store Sales](Images/store_sales.png)

**5. Sales Distribution**

![Sales Distribution](Images/sales_distribution.png)

## 9. SQL Analysis Using MySQL

MySQL was used to store historical sales data and perform SQL-based analysis.

The SQL analysis focuses on:

- Total sales across stores and products.
- Monthly and yearly sales trends.
- Store-wise sales performance.
- Product-wise sales performance.
- Identifying high-performing products.
- Understanding demand patterns.

SQL scripts are available in the `SQL` folder.

## 10. Feature Engineering

Feature engineering was performed to extract useful information from historical sales data and improve forecasting performance.

### Calendar Features

- Year
- Month
- Day
- Day of the week
- Week of the year
- Weekend indicator

### Lag Features

- Lag 1
- Lag 7
- Lag 30

These features represent previous sales values and help capture recent demand patterns.

### Rolling Mean Features

- Rolling Mean 7
- Rolling Mean 30

These features represent average sales over previous time periods and help identify short-term and longer-term demand patterns.

**Output:** `featured_train.csv`

## 11. Machine Learning Models

Three machine learning models were trained and evaluated to identify the model that performed best on the historical validation data.

The models used were:

1. Linear Regression
2. Random Forest Regressor
3. XGBoost Regressor

### Model Evaluation Metrics

The following evaluation metrics were used:

- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted sales.
- **RMSE (Root Mean Squared Error):** Measures prediction errors while giving greater weight to larger errors.
- **WAPE (Weighted Absolute Percentage Error):** Measures the total absolute prediction error relative to total actual sales.

### Model Comparison Results

| Model | MAE | RMSE | WAPE |
|---|---:|---:|---:|
| XGBoost | 6.11 | 7.94 | 10.39% |
| Random Forest | 6.33 | 8.27 | 10.77% |
| Linear Regression | 7.06 | 9.24 | 12.01% |

Based on the historical validation results, XGBoost achieved the lowest MAE, RMSE, and WAPE among the three models.

Therefore, XGBoost was selected as the best-performing model for generating future demand forecasts.

**Model outputs:**

- `model_comparison.csv`
- `best_demand_model.pkl`
- `model_features.pkl`

## 12. Demand Forecasting

The selected XGBoost model was used to generate future sales predictions for the period from January 1, 2018, to March 31, 2018.

The forecasting process covers:

- 10 stores.
- 50 products.
- 90 forecast days.
- 45,000 store-product-date predictions.

### Forecasting Results

| Metric | Result |
|---|---:|
| Forecast Period | 01-Jan-2018 to 31-Mar-2018 |
| Total Forecast Records | 45,000 |
| Number of Stores | 10 |
| Number of Products | 50 |
| Total Predicted Units | Approximately 2,226,303 |
| Average Predicted Sales per Record | Approximately 49.47 units |

The forecast results provide estimated product demand for each store over the selected forecasting period.

**Output:** `forecast_results.csv`

The historical validation metrics describe model performance on the validation period. They should not be interpreted as a guarantee of accuracy for the full 90-day forecast.

## 13. Business Insights and Recommendations

The analysis of historical retail sales data provides useful insights into product demand, store performance, and sales patterns. These insights can help businesses understand customer demand and improve their inventory planning decisions.

### 13.1 Business Insights

**1. Sales Trends**

- Monthly and yearly sales analysis helps identify changes in demand over time.
- Understanding sales patterns can help businesses plan inventory according to different periods.
- Historical sales trends provide a foundation for estimating future demand.

**2. Product Performance**

- Product-wise analysis helps identify products with relatively higher and lower sales.
- Products with consistently higher demand may require closer inventory monitoring.
- Products with lower demand can be reviewed to avoid unnecessary stock accumulation.

**3. Store Performance**

- Store-wise analysis helps compare sales performance across different locations.
- Differences in product demand across stores indicate the importance of location-specific inventory planning.
- Store-level demand analysis can support better product allocation decisions.

**4. Demand Forecasting**

- The forecasting model generates estimated demand for individual products across different stores.
- The forecast provides a forward-looking view of expected unit sales.
- These predictions can help businesses prepare for anticipated demand rather than relying only on historical sales figures.

**5. Model Performance**

- XGBoost achieved the lowest MAE, RMSE, and WAPE among the three evaluated models.
- Its historical validation performance indicates that it was the most suitable model among the tested alternatives for this project.

### 13.2 Business Recommendations

Based on the analysis and forecasting results, the following recommendations can be considered:

| Area | Recommendation | Expected Business Benefit |
|---|---|---|
| Inventory Planning | Use product-wise demand forecasts when planning stock requirements. | Better alignment between expected demand and stock availability. |
| High-Demand Products | Monitor products with consistently higher sales and review their replenishment requirements. | Reduced risk of stock shortages. |
| Low-Demand Products | Review products with consistently lower sales before placing additional orders. | Reduced risk of excess inventory. |
| Store-Level Planning | Consider individual store demand when allocating products. | Better distribution of products across stores. |
| Seasonal Planning | Use historical monthly and yearly sales patterns when preparing inventory plans. | Improved preparation for changing demand. |
| Forecast Monitoring | Compare predicted sales with actual sales regularly. | Better understanding of forecasting performance. |
| Model Improvement | Retrain and evaluate forecasting models when new sales data becomes available. | Improved forecasting over time. |

### 13.3 Overall Business Value

The project provides a data-driven approach to understanding historical sales behaviour and estimating future product demand.

By combining historical sales analysis, machine learning-based forecasting, SQL analysis, and Power BI dashboards, businesses can gain better visibility into product and store performance.

The forecasting outputs can serve as an input for future inventory planning activities, helping businesses work towards reducing excess stock and minimizing potential stock shortages.

**Note:** These recommendations are intended to support inventory planning. Actual reorder quantities, safety stock, and inventory optimization require additional information such as current inventory levels, supplier lead times, replenishment schedules, and stockout data, which are not available in the current dataset.

## 14. Forecast Validation

A separate validation script was developed to check the generated forecast output.

The validation process checks:

- Required columns are available.
- Expected number of records is present.
- Forecast dates fall within the expected period.
- All expected stores and products are represented.
- Missing values are identified.
- Duplicate IDs are checked.
- Negative predicted sales values are checked.

**Script:** `validate_submission.py`

These checks verify the structure and basic consistency of the forecast output. They do not independently establish forecast accuracy.

## 15. Power BI Dashboard

An interactive Power BI dashboard was developed to present historical sales analysis, product performance, store performance, demand forecasts, and model evaluation results.

The dashboard contains five pages.

### 15.1 Sales Overview

Provides an overall view of historical sales, including total units sold, total sales records, number of stores, number of products, and average daily sales.

![Sales Overview](Images/Dashboard/sales_overview.png)

### 15.2 Product Analysis

Presents product-level sales performance and helps identify products with higher and lower demand.

![Product Analysis](Images/Dashboard/product_analysis.png)

### 15.3 Store Performance

Provides a comparison of sales performance across different stores.

![Store Performance](Images/Dashboard/store_performance.png)

### 15.4 Demand Forecast Analysis

Displays predicted demand across stores and products for the forecast period.

![Demand Forecast Analysis](Images/Dashboard/demand_forecast_analysis.png)

### 15.5 Model Performance Analysis

Compares the machine learning models using MAE, RMSE, and WAPE to identify the best-performing model.

![Model Performance Analysis](Images/Dashboard/model_performance_analysis.png)

**Power BI File:** `PowerBI/Store_Item_Demand_Forecasting.pbix`

## 16. Project Documentation

The project includes two formal documents describing its business requirements and functional implementation.

### Business Requirements Document (BRD)

The BRD describes:

- Business problem and background.
- Project objectives.
- Project scope.
- Business requirements.
- Expected outcomes.
- Assumptions and limitations.
- Success criteria.

### Functional Requirements Document (FRD)

The FRD describes:

- Solution overview and workflow.
- Dataset inputs.
- Data cleaning and preprocessing.
- Exploratory data analysis.
- Feature engineering.
- SQL analysis.
- Machine learning model development.
- Model evaluation.
- Demand forecasting.
- Forecast validation.
- Power BI dashboard implementation.

Both documents are available in Word and PDF formats in the `Documentation` folder.

## 17. Project Structure

```text
Demand Forecasting and Inventory Optimization/
│
├── Dataset/
│   ├── train.csv
│   ├── test.csv
│   ├── sample_submission.csv
│   ├── cleaned_train.csv
│   ├── featured_train.csv
│   ├── forecast_results.csv
│   ├── submission.csv
│   ├── model_comparison.csv
│   ├── best_demand_model.pkl
│   └── model_features.pkl
│
├── Python/
│   ├── data_cleaning.py
│   ├── data_inspection.py
│   ├── exploratory_data_analysis.py
│   ├── feature_engineering.py
│   ├── forecasting.py
│   ├── load_sales_to_mysql.py
│   ├── model_training.py
│   └── validate_submission.py
│
├── SQL/
│   ├── Data_Analysis.sql
│   └── Demand_Trend_Analysis.sql
│
├── Images/
│   ├── monthly_sales_trend.png
│   ├── yearly_sales_trend.png
│   ├── top_products.png
│   ├── store_sales.png
│   ├── sales_distribution.png
│   │
│   └── Dashboard/
│       ├── sales_overview.png
│       ├── product_analysis.png
│       ├── store_performance.png
│       ├── demand_forecast_analysis.png
│       └── model_performance_analysis.png
│
├── PowerBI/
│   └── Store_Item_Demand_Forecasting.pbix
│
├── Documentation/
│   ├── BRD_Demand_Forecasting_and_Inventory_Optimization.docx
│   ├── BRD_Demand_Forecasting_and_Inventory_Optimization.pdf
│   ├── FRD_Demand_Forecasting_and_Inventory_Optimization.docx
│   └── FRD_Demand_Forecasting_and_Inventory_Optimization.pdf
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 18. Installation and Execution

### Step 1: Clone the Repository

```bash
git clone <repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd "Demand Forecasting and Inventory Optimization"
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### Step 4: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 5: Execute the Python Scripts

Run the Python scripts in the appropriate workflow order:

1. `data_inspection.py`
2. `data_cleaning.py`
3. `exploratory_data_analysis.py`
4. `load_sales_to_mysql.py`
5. `feature_engineering.py`
6. `model_training.py`
7. `forecasting.py`
8. `validate_submission.py`

**Note:** Ensure that the dataset files, MySQL configuration, and required dependencies are available before executing the scripts. The execution order should follow the input and output dependencies defined in the individual scripts.

### Step 6: SQL Analysis

- Create the required MySQL database.
- Load the historical sales data.
- Execute the SQL scripts available in the `SQL` folder.

### Step 7: Power BI Dashboard

Open the `.pbix` file using Power BI Desktop. Configure the data source paths if required to refresh the dashboard.

## 19. Key Project Outcomes

- Analyzed 913,000 historical sales records.
- Identified sales patterns across 10 stores and 50 products.
- Performed data cleaning and feature engineering.
- Conducted SQL-based sales analysis using MySQL.
- Trained and compared three machine learning models.
- Selected XGBoost based on historical validation results.
- Generated 45,000 future demand predictions.
- Created forecast validation checks.
- Developed a five-page interactive Power BI dashboard.
- Prepared BRD and FRD project documentation.
- Identified business insights and recommendations to support inventory planning.

## 20. Limitations and Future Enhancements

### Current Limitations

- The dataset contains unit sales rather than revenue or product pricing information.
- Inventory-on-hand and stockout information are not available.
- Supplier lead times and replenishment details are not included.
- Forecasting results are based on historical sales patterns.
- The project does not currently implement an automated inventory replenishment or optimization system.

### Future Enhancements

- Integrate real-time inventory data.
- Include product pricing and promotional information.
- Incorporate supplier lead times.
- Develop safety stock calculations.
- Implement reorder point recommendations.
- Build automated inventory replenishment planning.
- Evaluate forecasting performance using additional validation periods.

## 21. Conclusion

This project demonstrates how historical retail sales data can be used to understand demand patterns and generate future demand forecasts using machine learning.

By combining Python, MySQL, SQL, and Power BI, the project provides a complete analytical workflow covering data preparation, sales analysis, model development, forecasting, validation, and dashboard reporting.

The forecasting results and business insights can serve as a foundation for future inventory planning and optimization capabilities.