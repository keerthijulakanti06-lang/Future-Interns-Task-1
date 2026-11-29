
import pandas as pd
import matplotlib.pyplot as plt

print("FUTURE INTERNS - SALES ANALYSIS")

# Load dataset
data = pd.read_csv("data/train.csv")

# Convert date column
data["date"] = pd.to_datetime(data["date"])

# 1. Daily Sales Analysis
daily_sales = data.groupby("date")["sales"].sum()

plt.figure(figsize=(12, 5))
plt.plot(daily_sales.index, daily_sales.values)
plt.title("Daily Store Sales Trend")
plt.xlabel("Date")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/daily_sales.png")
plt.show()

# 2. Top 10 Stores
store_sales = data.groupby("store_nbr")["sales"].sum()
top_stores = store_sales.sort_values(ascending=False).head(10)

plt.figure(figsize=(10, 5))
top_stores.plot(kind="bar")
plt.title("Top 10 Stores by Sales")
plt.xlabel("Store Number")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("outputs/top_stores.png")
plt.show()

# 3. Sales by Product Family
family_sales = data.groupby("family")["sales"].sum()
family_sales = family_sales.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 5))
family_sales.plot(kind="bar")
plt.title("Top 10 Product Families by Sales")
plt.xlabel("Product Family")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/product_sales.png")
plt.show()

print("\nALL THREE GRAPHS CREATED SUCCESSFULLY!")
print("Check your outputs folder.")
# Sales Analysis
print("\n===== SALES ANALYSIS =====")

print("Total Sales:", data["sales"].sum())

print("Average Sales:", data["sales"].mean())

print("Maximum Sales:", data["sales"].max())

print("Minimum Sales:", data["sales"].min())

print("Total Records:", len(data))
# Sales by Product Family

print("\n===== SALES BY PRODUCT FAMILY =====")

family_sales = data.groupby("family")["sales"].sum()

family_sales = family_sales.sort_values(ascending=False)

print(family_sales.head(10))
import matplotlib.pyplot as plt

# Top 10 Product Families Graph

plt.figure(figsize=(12, 6))

family_sales.head(10).plot(kind="bar")

plt.title("Top 10 Product Families by Sales")

plt.xlabel("Product Family")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/top_10_families.png")

plt.show()

print("Product Family Graph Created Successfully!")
# Monthly Sales Analysis

data["date"] = pd.to_datetime(data["date"])

monthly_sales = data.groupby(
    data["date"].dt.to_period("M")
)["sales"].sum()

print("\n===== MONTHLY SALES =====")
print(monthly_sales.head(12))
# Monthly Sales Trend Graph

plt.figure(figsize=(12, 6))

monthly_sales.plot(kind="line", marker="o")

plt.title("Monthly Sales Trend")

plt.xlabel("Month")

plt.ylabel("Total Sales")

plt.xticks(rotation=45)

plt.grid(True)

plt.tight_layout()

plt.savefig("outputs/monthly_sales_trend.png")

plt.show()

print("Monthly Sales Graph Created Successfully!")
# Sales by Store

print("\n===== SALES BY STORE =====")

store_sales = data.groupby("store_nbr")["sales"].sum()

store_sales = store_sales.sort_values(ascending=False)

print(store_sales.head(10))
# Top 10 Stores Graph

plt.figure(figsize=(12, 6))

store_sales.head(10).plot(kind="bar")

plt.title("Top 10 Stores by Total Sales")

plt.xlabel("Store Number")

plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("outputs/top_10_stores.png")

plt.show()

print("Store Performance Graph Created Successfully!")
# Promotion Analysis

print("\n===== PROMOTION ANALYSIS =====")

promo_sales = data.groupby("onpromotion")["sales"].mean()

print(promo_sales)
# Promotion Comparison

data["promotion_status"] = data["onpromotion"].apply(
    lambda x: "Promoted" if x > 0 else "Not Promoted"
)

promotion_comparison = data.groupby(
    "promotion_status"
)["sales"].mean()

plt.figure(figsize=(8, 5))

promotion_comparison.plot(kind="bar")

plt.title("Average Sales: Promoted vs Not Promoted")

plt.xlabel("Promotion Status")

plt.ylabel("Average Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("outputs/promotion_comparison.png")

plt.show()

print("Promotion Comparison Graph Created Successfully!")
# Day-wise Sales Analysis

data["day_name"] = data["date"].dt.day_name()

day_sales = data.groupby("day_name")["sales"].mean()

day_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

day_sales = day_sales.reindex(day_order)

print("\n===== DAY-WISE SALES ANALYSIS =====")

print(day_sales)
# Day-wise Sales Graph

plt.figure(figsize=(10, 5))

day_sales.plot(kind="bar")

plt.title("Average Sales by Day of the Week")

plt.xlabel("Day of the Week")

plt.ylabel("Average Sales")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/day_wise_sales.png")

plt.show()

print("Day-wise Sales Graph Created Successfully!")
# Year-wise Sales Analysis

data["year"] = data["date"].dt.year

year_sales = data.groupby("year")["sales"].sum()

print("\n===== YEAR-WISE SALES =====")

print(year_sales)
# Year-wise Sales Graph

plt.figure(figsize=(10, 5))

year_sales.plot(kind="bar")

plt.title("Year-wise Total Sales")

plt.xlabel("Year")

plt.ylabel("Total Sales")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig("outputs/year_wise_sales.png")

plt.show()

print("Year-wise Sales Graph Created Successfully!")

