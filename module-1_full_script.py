# ─── Cell 1 ───

import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv('Telco-Customer-Churn.csv')

# Convert TotalCharges into numeric format
df['TotalCharges'] = pd.to_numeric(
    df['TotalCharges'].astype(str).str.strip(),
    errors='coerce'
)

# Fill missing values
df['TotalCharges'] = df['TotalCharges'].fillna(0)

# Encode Churn column
df['Churn_Numeric'] = (df['Churn'] == 'Yes').astype(int)

# Dataset shape
print("Dataset Shape:", df.shape)

# Data types
print("\nData Types:")
print(df.dtypes)

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Churn distribution
print("\nChurn Distribution:")
print(df['Churn'].value_counts(normalize=True))

# First five rows
print("\nFirst Five Rows:")
print(df.head())


# ─── Cell 2 ───

# TASK 2: Churn Analysis by Contract & Tenure

# 1. Churn by Contract Type
contract_churn = df.groupby('Contract')['Churn_Numeric'].agg(
    Customer_Count='count',
    Churn_Rate='mean'
)

contract_churn['Churn_Rate'] = (
    contract_churn['Churn_Rate'] * 100
).round(2)

print("--- Churn Rate by Contract Type ---")
print(contract_churn)

# 2. Create Tenure Groups
df['TenureGroup'] = pd.cut(
    df['tenure'],
    bins=[-1, 12, 24, 48, 72],
    labels=['0-1 yr', '1-2 yrs', '2-4 yrs', '4+ yrs']
)

# 3. Calculate Churn by Tenure
tenure_churn = df.groupby(
    'TenureGroup',
    observed=False
)['Churn_Numeric'].agg(
    Customer_Count='count',
    Churn_Rate='mean'
)

tenure_churn['Churn_Rate'] = (
    tenure_churn['Churn_Rate'] * 100
).round(2)

print("\n--- Churn Rate by Tenure Group ---")
print(tenure_churn)


# ─── Cell 3 ───

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix

# Select input features and target
feature_cols = ['tenure', 'MonthlyCharges', 'TotalCharges']
X = df[feature_cols]
y = df['Churn_Numeric']

# Split into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Create and train Random Forest model
model = RandomForestClassifier(
    n_estimators=100, random_state=42
)
model.fit(X_train, y_train)

# Predict customer churn
y_pred = model.predict(X_test)

# Classification report
print("Classification Report:\n")
print(classification_report(y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
print("\nConfusion Matrix:")
print(cm)


# ─── Cell 4 ───

from sklearn.metrics import classification_report, confusion_matrix

# Get probability of churn (class 1)
y_prob = model.predict_proba(X_test)[:, 1]

# Try a lower threshold
threshold = 0.35
y_pred_new = (y_prob >= threshold).astype(int)

print("Classification Report - Threshold 0.35:")
print(classification_report(y_test, y_pred_new))

print("Confusion Matrix - Threshold 0.35:")
print(confusion_matrix(y_test, y_pred_new))


# ─── Cell 5 ───
# ─── Custom Dataset Loaded: Telco-Customer-Churn.csv ───
import pandas as pd

df_custom = pd.read_csv('Telco-Customer-Churn.csv')
print(f"Dataset Shape: {df_custom.shape}")
df_custom.head()

# ─── Cell 6 ───
# ─── Custom Dataset Loaded: Telco-Customer-Churn.csv ───
import pandas as pd

df_custom = pd.read_csv('Telco-Customer-Churn.csv')
print(f"Dataset Shape: {df_custom.shape}")
df_custom.head()