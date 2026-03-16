# Customer Churn Analysis & Segmentation

## Project Overview

This project analyzes customer purchasing behavior using retail transaction data to identify churn patterns and segment customers based on their value and activity.

The goal is to:

* Detect customers who are likely to churn
* Understand purchasing behavior
* Identify high-value customer segments
* Provide actionable business insights

The project includes **data cleaning, feature engineering, churn analysis, machine learning, and customer segmentation**.

---

# Dataset

Dataset: **Online Retail Dataset**

It contains transactional data from a UK-based online retail store.

Main columns include:

| Column      | Description                |
| ----------- | -------------------------- |
| InvoiceNo   | Transaction ID             |
| StockCode   | Product ID                 |
| Description | Product description        |
| Quantity    | Quantity purchased         |
| InvoiceDate | Date of transaction        |
| UnitPrice   | Price per item             |
| CustomerID  | Unique customer identifier |
| Country     | Customer location          |

---

# Project Workflow

The analysis follows the pipeline below:

Raw Data
→ Data Cleaning
→ Feature Engineering (RFM Metrics)
→ Churn Definition
→ Customer Behavior Analysis
→ Churn Prediction Model
→ Customer Segmentation (K-Means)

---

# Project Structure

```
customer-churn-analysis
│
├── data
│   └── Online_Retail.xlsx
│
├── src
│   ├── data_cleaning.py
│   ├── feature_engineering.py
│   ├── churn_analysis.py
│   ├── churn_model.py
│   └── customer_segmentation.py
|   ├── run_pipeline.py
│
├── outputs
│   ├── customer_churn_data.csv
│   ├── customer_final_data.csv
│   ├── recency_distribution.png
│   ├── spending_vs_churn.png
|   ├── Online_retail_Cleaned.csv
│   ├── frequency_vs_churn.png
│   └── customer_segments.png
│
├── requirements.txt
└── README.md
```

---

# Feature Engineering

Customer-level features were created from transaction data.

### Key Features

| Feature             | Description                    |
| ------------------- | ------------------------------ |
| RecencyDays         | Days since last purchase       |
| PurchaseFrequency   | Number of orders               |
| TotalSpent          | Total customer spending        |
| AvgPurchaseInterval | Average time between purchases |
| AvgOrderValue       | Average order value            |
| CLV                 | Customer lifetime value        |

These features help capture **customer purchasing behavior**.

---

# Churn Definition

Customers were labeled as churned based on inactivity.

```
Churn = RecencyDays > 90
```

Customers inactive for more than **90 days** were considered churned.

---

# Machine Learning Model

Two models were used to predict churn:

* Logistic Regression
* Random Forest

Model features:

```
PurchaseFrequency
TotalSpent
AvgPurchaseInterval
AvgOrderValue
CLV
```

---

# Customer Segmentation

Customers were segmented using **K-Means clustering** based on RFM features.

Segments identified:

| Segment           | Description                       |
| ----------------- | --------------------------------- |
| VIP Customers     | High spending and frequent buyers |
| Loyal Customers   | Regular and consistent buyers     |
| At Risk Customers | Previously active but declining   |
| Lost Customers    | Inactive customers                |

---

# Key Insights

* VIP customers generate the majority of revenue.
* Lost customers show the highest churn rate.
* At-risk customers are potential targets for retention campaigns.
* Loyal customers maintain stable purchasing behavior.

---

# Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Matplotlib
* Seaborn

---

# How to Run the Project

Clone the repository:

```
git clone https://github.com/yourusername/customer-churn-analysis.git
```

Install dependencies:

```
pip install -r requirements.txt
```

Run scripts in order:

```
python src/data_cleaning.py
python src/feature_engineering.py
python src/customer_segmentation.py
python src/churn_analysis.py
python src/churn_model.py
```

---

# Future Improvements

Possible enhancements:

* Time-based churn prediction
* Hyperparameter tuning
* Interactive dashboards
* Deployment using Streamlit

---

# Author

Monika Kumawat
Data Analytics / Data Science Project
