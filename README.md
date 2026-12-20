# Telecom Customer Churn Prediction & Decision Modeling

## Project Overview

This project focuses on analyzing customer churn in a telecommunications company using Python and Machine Learning.

Customer churn refers to customers discontinuing their services. The objective of this project is to identify customers who are likely to leave the company and help businesses improve customer retention.

This project was completed as part of my Data Science practical learning and internship assignment.

## Dataset Information

- Dataset: Telco Customer Churn
- Total Records: 7,043 customers
- Total Columns: 21
- Target Variable: Churn

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Random Forest Classifier
- Jupyter Notebook

## Project Tasks

### Task 1: Data Loading and Inspection
- Loaded the telecom customer dataset.
- Inspected dataset dimensions and data types.
- Handled missing values in TotalCharges.
- Encoded the Churn column into numerical values.

### Task 2: Exploratory Data Analysis (EDA)
- Analyzed customer churn by contract type.
- Examined churn rates across customer tenure groups.
- Identified customer retention patterns.

### Task 3: Data Preprocessing
- Selected relevant numerical features.
- Prepared input variables and target variable.
- Split the dataset into training and testing sets.

### Task 4: Machine Learning Model
- Built a Random Forest classification model.
- Trained and tested the model.
- Evaluated performance using a classification report and confusion matrix.

### Task 5: Decision Threshold Optimization
- Tested the default classification threshold of 0.50.
- Experimented with a lower threshold of 0.35.
- Compared precision, recall, F1-score and accuracy.

## Key Findings

### Churn by Contract Type

- Month-to-month: 42.71%
- One-year contract: 11.27%
- Two-year contract: 2.83%

### Churn by Customer Tenure

- 0–1 year: 47.44%
- 1–2 years: 28.71%
- 2–4 years: 20.39%
- 4+ years: 9.51%

The analysis indicates that newer customers and customers with month-to-month contracts have higher churn rates.

## Model Performance

Random Forest model evaluation:

| Metric | Threshold 0.50 | Threshold 0.35 |
|---|---:|---:|
| Accuracy | 75% | 73% |
| Churn Precision | 54% | 49% |
| Churn Recall | 42% | 61% |
| Churn F1-score | 47% | 54% |

Reducing the classification threshold improved the model's ability to identify customers who may leave.

## Business Recommendations

1. Focus on retaining new customers during their first year.
2. Encourage month-to-month customers to consider longer-term contracts.
3. Identify high-risk customers and offer suitable retention incentives.
4. Monitor customer satisfaction and service quality.

## Project Structure

- `telco_customer_churn.py` – Python source code
- `telco_customer_churn.ipynb` – Jupyter Notebook
- `README.md` – Project documentation

## How to Run This Project

1. Download or clone this repository.
2. Install the required Python libraries.
3. Place `Telco-Customer-Churn.csv` in the project folder.
4. Run the Python script or open the notebook.

Install dependencies:

```bash
pip install pandas numpy scikit-learn
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Data cleaning and preprocessing
- Exploratory Data Analysis
- Customer churn analysis
- Machine Learning classification
- Model evaluation
- Confusion matrix interpretation
- Classification threshold adjustment
- Business decision-making using data

## Author

MCA Graduate | Data Science Learner

Interested in Data Science, Data Analytics, Python, Machine Learning and real-world business problem solving.
