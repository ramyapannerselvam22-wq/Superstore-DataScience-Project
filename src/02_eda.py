import pandas as pd
import matplotlib.pyplot as plt
csv_file = "Data/Sample_Superstore_Cleaned.csv"

df = pd.read_csv(csv_file)
# Calculate total sales for each category
category_sales = df.groupby("Category")["Sales"].sum()
print(category_sales)
category_sales.plot(kind="bar")
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()
# Sub-Category wise Sales Analysis
sub_category_sales = df.groupby("Sub-Category")["Sales"].sum()
sub_category_sales = sub_category_sales.sort_values(ascending=True)
plt.figure(figsize=(10,6))
sub_category_sales.plot(kind="barh", color="orange")
plt.title("Total Sales by Sub-Category")
plt.xlabel("Total Sales")
plt.ylabel("Sub-Category")
plt.grid(axis="x", linestyle="--", alpha=0.6)
plt.show
# Region-wise Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum()
region_sales = region_sales.sort_values(ascending=True)
plt.figure(figsize=(8,5))
region_sales.plot(kind="bar", color="green")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()
# Profit by Category
category_profit = df.groupby("Category")["Profit"].sum()
category_profit = category_profit.sort_values(ascending=True)
plt.figure(figsize=(8,5))
category_profit.plot(kind="barh", color="purple")
plt.title("Total Profit by Category")
plt.xlabel("Total Profit")
plt.ylabel("Category")
plt.grid(axis="x", linestyle="--", alpha=0.6)
plt.show()
# Profit vs Sales by Category
category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()
category_analysis.plot(kind="bar", figsize=(8,5))
plt.title("Sales vs Profit by Category")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.show()