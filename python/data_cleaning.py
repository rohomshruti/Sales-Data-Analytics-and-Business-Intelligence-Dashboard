
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load original dataset
file_path = BASE_DIR / "dataset" / "Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("ORIGINAL DATASET SHAPE:", df.shape)

# 1. Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], errors="coerce"
)

# 2. Check invalid dates
print("\nINVALID ORDER DATES:")
print(df["Order Date"].isna().sum())

print("\nINVALID SHIP DATES:")
print(df["Ship Date"].isna().sum())

# 3. Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# 4. Check numerical values
print("\nINVALID SALES:")
print((df["Sales"] <= 0).sum())

print("\nINVALID QUANTITY:")
print((df["Quantity"] <= 0).sum())

print("\nNEGATIVE PROFIT RECORDS:")
print((df["Profit"] < 0).sum())

# 5. Check discount range
print("\nDISCOUNT RANGE:")
print(df["Discount"].min(), "to", df["Discount"].max())

# 6. Check order and shipping date logic
print("\nSHIP DATE BEFORE ORDER DATE:")
print((df["Ship Date"] < df["Order Date"]).sum())

# 7. Create additional analytical columns
df["Order Year"] = df["Order Date"].dt.year
df["Order Month"] = df["Order Date"].dt.month
df["Order Month Name"] = df["Order Date"].dt.month_name()

# 8. Save cleaned dataset
output_path = BASE_DIR / "dataset" / "cleaned_superstore.csv"

df.to_csv(output_path, index=False, encoding="utf-8-sig")

print("\nCLEANING COMPLETED")
print("FINAL DATASET SHAPE:", df.shape)
print("SAVED TO:", output_path)
