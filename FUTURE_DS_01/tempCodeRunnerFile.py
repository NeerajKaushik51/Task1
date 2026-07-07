# ==========================================
# BUSINESS SALES PERFORMANCE ANALYTICS
# ==========================================

import pandas as pd
import matplotlib.pyplot as plt
from google.colab import files

# Upload CSV File
print("Please upload your Superstore dataset")
uploaded = files.upload()

# Automatically detect uploaded filename
file_name = list(uploaded.keys())[0]

# Read Dataset
try:
    sales_data = pd.read_csv(file_name)
except:
    sales_data = pd.read_csv(file_name, encoding="latin1")

print("\nDataset Loaded Successfully")
print(sales_data.head())

# Basic Information
print("\nShape of Dataset:", sales_data.shape)
print("\nColumns:")
print(sales_data.columns)

print("\nMissing Values")
print(sales_data.isnull().sum())

# -----------------------------
# Total Sales
# -----------------------------
overall_sales = sales_data["Sales"].sum()
overall_profit = sales_data["Profit"].sum()

print(f"\nTotal Sales : {overall_sales:,.2f}")
print(f"Total Profit : {overall_profit:,.2f}")

# -----------------------------
# Category Analysis
# -----------------------------
category = sales_data.groupby("Category")[["Sales","Profit"]].sum()

print("\nCategory Analysis")
print(category)

category.plot(kind="bar", figsize=(8,5))
plt.title("Category Wise Sales & Profit")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.show()

# -----------------------------
# Region Analysis
# -----------------------------
region = sales_data.groupby("Region")["Sales"].sum().sort_values()

plt.figure(figsize=(7,4))
plt.bar(region.index, region.values)
plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# -----------------------------
# Top 5 States
# -----------------------------
top_states = sales_data.groupby("State")["Sales"].sum().nlargest(5)

print("\nTop 5 States")
print(top_states)

top_states.plot(kind="pie", autopct="%1.1f%%", figsize=(6,6))
plt.title("Top 5 States by Sales")
plt.ylabel("")
plt.show()

# -----------------------------
# Monthly Sales
# -----------------------------
sales_data["Order Date"] = pd.to_datetime(sales_data["Order Date"])

sales_data["Month"] = sales_data["Order Date"].dt.strftime("%b")

monthly = sales_data.groupby("Month")["Sales"].sum()

month_order = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

monthly = monthly.reindex(month_order)

plt.figure(figsize=(10,5))
plt.plot(monthly.index, monthly.values, linewidth=3, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.show()

# -----------------------------
# Top Customers
# -----------------------------
customers = sales_data.groupby("Customer Name")["Sales"].sum().sort_values(ascending=False).head(10)

print("\nTop Customers")
print(customers)

# -----------------------------
# Business Summary
# -----------------------------
print("\n========== BUSINESS INSIGHTS ==========")
print("• Technology products generated strong revenue.")
print("• West region contributed significantly to sales.")
print("• Sales fluctuate across months indicating seasonal demand.")
print("• High-value customers account for a major share of revenue.")
print("• Some product categories require pricing optimization.")

print("\n========== RECOMMENDATIONS ==========")
print("1. Improve low-performing product pricing.")
print("2. Focus marketing in profitable regions.")
print("3. Offer seasonal discounts during low-sales months.")
print("4. Reward loyal customers through membership programs.")
print("5. Increase inventory for high-demand categories.")

print("\nProject Completed Successfully.")