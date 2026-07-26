import pandas as pd
file_path = "Data/processed/superstore_final.csv"
df = pd.read_csv(file_path)
print("Dataset Loaded Successfully")
print(df.head())
df = df.drop([
    "Row ID",
    "Order ID",
    "Customer ID",
    "Customer Name",
    "Product ID",
    "Product Name",
    "Postal Code"
], axis=1)
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
df["Order_Year"] = df["Order Date"].dt.year
df["Order_Month"] = df["Order Date"].dt.month
df["Delivery_Delay"] = (df["Ship Date"] - df["Order Date"]).dt.days
df = pd.get_dummies(
    df,
    columns=["Ship Mode", "Segment", "Region", "Category", "Sub-Category"],
    drop_first=True
)
X = df.drop([
    "Profit",
    "Profit_Margin",
    "Order Date",
    "Ship Date",
    "Country",
    "City",
    "State"
], axis=1)
y = df["Profit"]
print("Step 5 completed")
print("X shape:", X.shape)
print("y shape:", y.shape)
print("\nFeature Names:")
print(X.columns.tolist())
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print("Step 6 completed")
print("X_train shape:", X_train.shape)
from sklearn.ensemble import RandomForestRegressor
model = RandomForestRegressor(
    n_estimators=500,
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    max_features="sqrt",
    random_state=42
)
print("Model created")
model.fit(X_train, y_train)
y_pred = model.predict(X_test)
from sklearn.metrics import mean_absolute_error, r2_score
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print("\nMODEL PERFORMANCE")
print("MAE:", mae)
print("R2 Score:", r2)
sample = X_test.iloc[[0]]
prediction = model.predict(sample)
print("\nSAMPLE PREDICTION")
print("Predicted Profit:", prediction[0])
import joblib
joblib.dump(model, "models/superstore_profit_model.pkl")
joblib.dump(X.columns.tolist(), "models/model_features.pkl")
print("\nModel saved successfully!")





