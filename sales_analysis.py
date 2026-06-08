import pandas as pd
import matplotlib.pyplot as plt

# ======================================
# LOAD DATASET
# ======================================

df = pd.read_csv("data/Sample - Superstore.csv", encoding="latin1")

print("===== DATASET INFO =====")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns)

# ======================================
# KPI ANALYSIS
# ======================================

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
avg_order_value = total_sales / total_orders

print("\n===== KPI REPORT =====")
print(f"Total Sales: ${total_sales:.2f}")
print(f"Total Profit: ${total_profit:.2f}")
print(f"Total Orders: {total_orders}")
print(f"Average Order Value: ${avg_order_value:.2f}")

# ======================================
# SALES BY REGION
# ======================================

sales_region = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
sales_region.plot(kind="bar")
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("screenshots/sales_by_region.png")
plt.close()

# ======================================
# CATEGORY DISTRIBUTION
# ======================================

category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(7,7))
category_sales.plot(
    kind="pie",
    autopct="%1.1f%%"
)
plt.title("Category Distribution")
plt.ylabel("")
plt.savefig("screenshots/category_distribution.png")
plt.close()

# ======================================
# PROFIT BY CATEGORY
# ======================================

profit_category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(8,5))
profit_category.plot(kind="bar")
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig("screenshots/profit_by_category.png")
plt.close()

# ======================================
# MONTHLY SALES TREND
# ======================================

df["Order Date"] = pd.to_datetime(df["Order Date"])

monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
      .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

plt.figure(figsize=(12,5))
monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("screenshots/monthly_sales_trend.png")
plt.close()

# ======================================
# TOP 10 PRODUCTS
# ======================================

top_products = (
    df.groupby("Product Name")["Sales"]
      .sum()
      .sort_values(ascending=False)
      .head(10)
)

plt.figure(figsize=(12,6))
top_products.plot(kind="bar")
plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig("screenshots/top10_products.png")
plt.close()

# ======================================
# TOP REGION & CATEGORY
# ======================================

top_region = sales_region.idxmax()
top_category = category_sales.idxmax()

print("\n===== BUSINESS INSIGHTS =====")
print("Top Region:", top_region)
print("Top Category:", top_category)

print("\nCharts saved successfully in screenshots folder.")