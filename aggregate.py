
# ISM2411 Lab 15 - Aggregate & Chart
# Author: Josemaria Villanueva

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# ==========================================
# Exercise 1: Revenue by Region
# Which region generates the most revenue?
# ==========================================

region = df.groupby("region")["revenue"].sum().reset_index()
region = region.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(region["region"], region["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = region.iloc[0]

print("\nExercise 1")
print(f"{top['region']} generated the most revenue, "
      f"with ${top['revenue']:,.2f}.")

# ==========================================
# Exercise 2: Monthly Revenue Trend
# Which month generates the most revenue?
# ==========================================

df["month"] = df["order_date"].dt.month

monthly = df.groupby("month")["revenue"].sum()
monthly = monthly.reindex(range(1, 13), fill_value=0)

plt.figure(figsize=(10, 6))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak_month = monthly.idxmax()
average = monthly.mean()
above_average = (monthly.max() / average - 1) * 100

print("\nExercise 2")
print(f"Month {peak_month} had the highest revenue, "
      f"{above_average:.2f}% above the monthly average.")

# ==========================================
# Exercise 3: Order Size Distribution
# How is revenue distributed across orders?
# ==========================================

plt.figure(figsize=(10, 6))
sns.histplot(data=df, x="revenue", bins=20, color="steelblue")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
skewness = df["revenue"].skew()

print("\nExercise 3")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")

if skewness > 0.5:
    print("The distribution is right-skewed. The median is "
          "more representative because large orders influence the mean.")
elif skewness < -0.5:
    print("The distribution is left-skewed. The median is "
          "less affected by unusually small orders.")
else:
    print("The distribution is approximately symmetric, "
          "so both the mean and median are useful.")

# ==========================================
# Exercise 4: Custom Business Question
# Which region has the highest average order value?
# ==========================================

# A bar chart makes it easy to compare average
# customer spending across different regions.

avg_order = df.groupby("region")["revenue"].mean()
avg_order = avg_order.sort_values(ascending=False)

plt.figure(figsize=(10, 6))
plt.bar(avg_order.index, avg_order.values, color="seagreen")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print("\nExercise 4")
print(f"{avg_order.idxmax()} has the highest average "
      f"order value at ${avg_order.max():,.2f}.")

# ==========================================
# Exercise 5: Seaborn Version
# ==========================================

# Exercise 3 uses Seaborn instead of matplotlib's
# histogram function. Seaborn provides a clean visual
# appearance and accepts DataFrame columns directly.

# ==========================================
# Exercise 6: Multiple Aggregations
# ==========================================

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "size")
)

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print("\nExercise 6")
print(summary)

print(f"Region with most orders: "
      f"{summary['order_count'].idxmax()}")

print(f"Region with highest average order value: "
      f"{summary['average_order_value'].idxmax()}")

# ==========================================
# Exercise 7: Script Organization
# ==========================================

# Each exercise is separated by a section comment
# explaining the business question being answered.

# ==========================================
# Exercise 6 - Findings
# ==========================================

# South had the most orders with 1,465 orders.
# North had the highest average order value at $454.00.


# ==========================================
# Self-Assessment
# ==========================================

# Question 1:
# I think all four charts are easy to understand because
# they have descriptive titles and clearly labeled axes.
# However, adding values above the bars and highlighting
# the peak month could help readers identify the main
# findings even faster.

# Question 2:
# South generated $605,454.95 in total revenue, which
# was 28.61% above the average regional revenue.
#
# December had the highest monthly revenue, which was
# 26.48% above the monthly average.
#
# The mean order size was $409.32, while the median was
# $144.99. The distribution is right-skewed, meaning
# that large orders increase the mean and make the
# median more representative of a typical order.

# Question 3:
# The most challenging part was choosing the appropriate
# chart for each business question and interpreting the
# results. This lab helped me understand how to turn
# raw data into useful business insights and communicate
# findings through charts and numerical evidence.