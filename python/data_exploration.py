
import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv(
    r"C:\Sales-Data-Analytics\dataset\Sample - Superstore.csv",
    encoding="latin1"
)
# Display first five records
print("\nFIRST FIVE RECORDS")
print(df.head())

# Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# Column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Data types and non-null counts
print("\nDATASET INFORMATION")
df.info()

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())
