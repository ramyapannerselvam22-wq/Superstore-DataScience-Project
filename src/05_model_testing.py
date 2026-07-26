import pandas as pd
import joblib
model = joblib.load("models/superstore_profit_model.pkl")
print("Model Loaded Successfully!")
df = pd.read_csv("Data/processed/superstore_final.csv")
print("Dataset Loaded Successfully!")
df = df.drop([
    "Row ID",
    "Order ID",
    "Customer ID",
    "Customer Name",
    "Product ID",
    "Product Name",
    "Postal Code",
    "Country",
    "City",
    "State"
], axis=1)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Order_Year"] = df["Order Date"].dt.year
df["Order_Month"] = df["Order Date"].dt.month
df["Delivery_Delay"] = (df["Ship Date"] - df["Order Date"]).dt.days
df = pd.get_dummies(
    df,
    columns=[
        "Ship Mode",
        "Segment",
        "Region",
        "Category",
        "Sub-Category"
    ],
    drop_first=True
)
X = df.drop([
    "Profit",
    "Profit_Margin",
    "Order Date",
    "Ship Date"
], axis=1)
predictions = model.predict(X)
results = pd.DataFrame({
    "Actual Profit": df["Profit"],
    "Predicted Profit": predictions
})
print("\nFirst 10 Predictions")
print(results.head(10))