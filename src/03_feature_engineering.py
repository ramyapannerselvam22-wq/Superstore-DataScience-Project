import pandas as pd
file_path = "Data/Sample_Superstore_Cleaned.csv"
df = pd.read_csv(file_path)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Profit_Margin"] = df["Profit"] / df["Sales"]
df["Order_Year"] = df["Order Date"].dt.year
df["Order_Month"] = df["Order Date"].dt.month
df["Order_Day"] = df["Order Date"].dt.day
df["Delivery_Delay"] = (df["Ship Date"] - df["Order Date"]).dt.days
df["Discount_Impact"] = df["Sales"] * df["Discount"]
df = df.dropna()
import os
output_path = "Data/processed/superstore_final.csv"
# create folder if not exists
os.makedirs("Data/processed", exist_ok=True)
df.to_csv(output_path, index=False)
print("Feature Engineering Completed Successfully!")