# Telecom Customer Churn Prediction & Decision Modeling

## 1. Project Overview

This project analyses customer churn in a telecommunications company. The objective is to understand customer churn patterns and develop a machine learning model to identify customers who may leave the company.

## 2. Dataset

- Dataset: Telco Customer Churn
- Total records: 7,043 customers
- Total columns: 21
- Target variable: Churn

## 3. Tools and Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier

## 4. Data Cleaning and Preparation

- Loaded the dataset using Pandas.
- Converted `TotalCharges` into numeric format.
- Handled missing values by replacing them with 0.
- Converted the Churn column into numerical values:
  - Yes = 1
  - No = 0

## 5. Exploratory Data Analysis

### Churn by Contract Type

| Contract Type | Customers | Churn Rate |
|---|---:|---:|
| Month-to-month | 3,875 | 42.71% |
| One year | 1,473 | 11.27% |
| Two year | 1,695 | 2.83% |

### Churn by Tenure

| Tenure Group | Customers | Churn Rate |
|---|---:|---:|
| 0–1 year | 2,186 | 47.44% |
| 1–2 years | 1,024 | 28.71% |
| 2–4 years | 1,594 | 20.39% |
| 4+ years | 2,239 | 9.51% |

## 6. Machine Learning Model

A Random Forest Classifier was trained using three numerical features:

- Tenure
- Monthly Charges
- Total Charges

The dataset was divided into training and testing sets using an 80:20 split.

## 7. Model Evaluation

### Original Model (Threshold 0.50)

- Accuracy
