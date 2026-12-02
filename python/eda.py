
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = BASE_DIR / "dataset" / "cleaned_superstore.csv"

df = pd.read_csv(file_path)

print("DATASET SHAPE:", df.shape)

# 1. Overall Business Performance
print("\n========== OVERALL BUSINESS PERFORMANCE ==========")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_customers = df["Customer ID"].nunique()
total_quantity = df["Quantity"].sum()
average_discount = df["Discount"].mean()

print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Customers:", total_customers)
print("Total Quantity Sold:", total_quantity)
print("Average Discount:", round(average_discount * 100, 2), "%")

# 2. Sales by Category
print("\n========== SALES BY CATEGORY ==========")

category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales.sort_values(ascending=False))

# 3. Profit by Category
print("\n========== PROFIT BY CATEGORY ==========")

category_profit = df.groupby("Category")["Profit"].sum()
print(category_profit.sort_values(ascending=False))

# 4. Sales by Region
print("\n========== SALES BY REGION ==========")

region_sales = df.groupby("Region")["Sales"].sum()
print(region_sales.sort_values(ascending=False))

# 5. Profit by Region
print("\n========== PROFIT BY REGION ==========")

region_profit = df.groupby("Region")["Profit"].sum()
print(region_profit.sort_values(ascending=False))

# 6. Top 10 Products by Sales
print("\n========== TOP 10 PRODUCTS BY SALES ==========")

top_products = (
    df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# 7. Top 10 Customers by Sales
print("\n========== TOP 10 CUSTOMERS BY SALES ==========")

top_customers = (
    df.groupby("Customer Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customers)

# 8. Monthly Sales Analysis
print("\n========== MONTHLY SALES ANALYSIS ==========")

monthly_sales = (
    df.groupby(["Order Year", "Order Month"])["Sales"]
    .sum()
    .reset_index()
)

print(monthly_sales.to_string(index=False))

# 9. Loss-Making Products
print("\n========== LOSS-MAKING PRODUCTS ==========")

loss_products = (
    df.groupby("Product Name")["Profit"]
    .sum()
    .sort_values()
    .head(10)
)

print(loss_products)

# 10. Sales by Segment
print("\n========== SALES BY CUSTOMER SEGMENT ==========")

segment_sales = df.groupby("Segment")["Sales"].sum()
print(segment_sales.sort_values(ascending=False))

# 11. Save EDA results
output_path = BASE_DIR / "reports" / "eda_results.txt"

with open(output_path, "w", encoding="utf-8") as file:
    file.write("SALES DATA ANALYTICS - EDA RESULTS\n\n")

    file.write("OVERALL BUSINESS PERFORMANCE\n")
    file.write(f"Total Sales: {total_sales:.2f}\n")
    file.write(f"Total Profit: {total_profit:.2f}\n")
    file.write(f"Total Orders: {total_orders}\n")
    file.write(f"Total Customers: {total_customers}\n")
    file.write(f"Total Quantity Sold: {total_quantity}\n")
    file.write(f"Average Discount: {average_discount * 100:.2f}%\n\n")

    file.write("SALES BY CATEGORY\n")
    file.write(category_sales.sort_values(ascending=False).to_string())
    file.write("\n\nPROFIT BY CATEGORY\n")
    file.write(category_profit.sort_values(ascending=False).to_string())
    file.write("\n\nSALES BY REGION\n")
    file.write(region_sales.sort_values(ascending=False).to_string())
    file.write("\n\nPROFIT BY REGION\n")
    file.write(region_profit.sort_values(ascending=False).to_string())
    file.write("\n\nTOP 10 PRODUCTS BY SALES\n")
    file.write(top_products.to_string())
    file.write("\n\nTOP 10 CUSTOMERS BY SALES\n")
    file.write(top_customers.to_string())
    file.write("\n\nMONTHLY SALES ANALYSIS\n")
    file.write(monthly_sales.to_string(index=False))
    file.write("\n\nLOSS-MAKING PRODUCTS\n")
    file.write(loss_products.to_string())
    file.write("\n\nSALES BY CUSTOMER SEGMENT\n")
    file.write(segment_sales.sort_values(ascending=False).to_string())

print("\nEDA COMPLETED SUCCESSFULLY")
print("EDA report saved to:", output_path)
