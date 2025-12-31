import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------------
# Create folders if not present
# -------------------------------
os.makedirs("visualizations", exist_ok=True)

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv("data/sales_data.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# -------------------------------
# Basic Data Cleaning
# -------------------------------
df.dropna(inplace=True)

# -------------------------------
# Basic Analysis
# -------------------------------
total_sales = df["Total_Sales"].sum()

product_sales = df.groupby("Product")["Total_Sales"].sum()
region_sales = df.groupby("Region")["Total_Sales"].sum()
daily_sales = df.groupby("Date")["Total_Sales"].sum()

best_product = product_sales.idxmax()
best_region = region_sales.idxmax()

print("\n----- Sales Analysis Summary -----")
print(f"Total Sales Generated : ₹{total_sales:,.2f}")
print(f"Top Selling Product   : {best_product}")
print(f"Top Performing Region : {best_region}")
print("---------------------------------\n")

# -------------------------------
# Visualization 1: Bar Chart
# -------------------------------
plt.figure(figsize=(8, 5))
product_sales.plot(kind="bar")
plt.title("Total Sales by Product", fontsize=14)
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("visualizations/product_sales_bar.png", dpi=300)
plt.show()

# -------------------------------
# Visualization 2: Line Chart
# -------------------------------
plt.figure(figsize=(8, 5))
plt.plot(daily_sales.index, daily_sales.values, marker="o")
plt.title("Sales Trend Over Time", fontsize=14)
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("visualizations/sales_trend_line.png", dpi=300)
plt.show()

# -------------------------------
# Visualization 3: Pie Chart
# -------------------------------
plt.figure(figsize=(6, 6))
plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Sales Distribution by Region", fontsize=14)
plt.tight_layout()
plt.savefig("visualizations/region_sales_pie.png", dpi=300)
plt.show()
