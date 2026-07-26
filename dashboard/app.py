import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import joblib
from datetime import datetime
st.set_page_config(
    page_title="Superstore Sales Dashboard",
    layout="wide"
)
st.title("📊 Superstore Sales Dashboard")
st.write("Welcome to the Superstore Data Science Project Dashboard")
st.markdown("---")
@st.cache_data
def load_data():
    return pd.read_csv("Data/processed/superstore_final.csv")

df = load_data()
model_path = "models/superstore_profit_model.pkl"
feature_path = "models/model_features.pkl"

@st.cache_resource
def load_model():
    model = joblib.load(model_path)
    model_features = joblib.load(feature_path)
    return model, model_features

model, model_features = load_model()
st.sidebar.header("Filter Dashboard")
category = st.sidebar.selectbox(
    "Select Category",
    ["All"] + sorted(df["Category"].unique())
)

region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + sorted(df["Region"].unique())
)
segment = st.sidebar.selectbox(
    "Select Segment",
    ["All"] + sorted(df["Segment"].unique())
)
filtered_df = df.copy()
if category != "All":
    filtered_df = filtered_df[filtered_df["Category"] == category]

if region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == region]
# KPI Calculations
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = len(filtered_df)
# KPI Section
with st.container():

    st.subheader("📈 Key Performance Indicators")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Sales",
            f"${total_sales:,.2f}",
            help="Total revenue from selected data"
        )

    with col2:
        st.metric(
            "Total Profit",
            f"${total_profit:,.2f}",
            help="Total profit from selected data"
        )

    with col3:
        st.metric(
            "Total Orders",
            f"{total_orders:,}",
            help="Number of transactions/orders in selected data"
        )
# Business Insight
st.subheader("📊 Business Insight")

full_sales = df["Sales"].sum()
filtered_sales = filtered_df["Sales"].sum()

sales_percentage = (filtered_sales / full_sales) * 100

st.write(
    f"""
Current Filters:

- Category: **{category}**
- Region: **{region}**
- Segment: **{segment}**

Total Sales for selected data: **${filtered_sales:,.2f}**

This selection contributes **{sales_percentage:.2f}%** of the total company sales.
"""
)
st.subheader("Dataset Preview")
st.dataframe(filtered_df.head())
st.subheader("Visual Analysis")
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")
    sales_by_category = filtered_df.groupby("Category")["Sales"].sum()

    fig, ax = plt.subplots()
    sales_by_category.plot(kind="bar", ax=ax)
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Sales")
    ax.set_title("Sales by Category")
    st.pyplot(fig)

with col2:
    st.subheader("Sales by Region")
    sales_by_region = filtered_df.groupby("Region")["Sales"].sum()

    fig, ax = plt.subplots()
    sales_by_region.plot(kind="bar", ax=ax)
    ax.set_xlabel("Region")
    ax.set_ylabel("Total Sales")
    ax.set_title("Sales by Region")
    st.pyplot(fig)
col3, col4 = st.columns(2)

with col3:
    st.subheader("Monthly Sales Trend")

    monthly_sales = filtered_df.groupby("Order_Month")["Sales"].sum()

    fig, ax = plt.subplots()
    monthly_sales.plot(kind="line", marker="o", ax=ax)
    ax.set_xlabel("Month")
    ax.set_ylabel("Total Sales")
    ax.set_title("Monthly Sales Trend")
    st.pyplot(fig)

with col4:
    st.subheader("Profit by Category")

    profit_by_category = filtered_df.groupby("Category")["Profit"].sum()

    fig, ax = plt.subplots()
    profit_by_category.plot(kind="bar", ax=ax)
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Profit")
    ax.set_title("Profit by Category")
    st.pyplot(fig)
st.markdown("---")
st.subheader("🔮 Profit Prediction (ML Model)")
sales_input = st.number_input(
    "Sales",
    min_value=0.0,
    value=100.0
)

quantity_input = st.number_input(
    "Quantity",
    min_value=1,
    value=1
)

discount_input = st.number_input(
    "Discount",
    min_value=0.0,
    max_value=1.0,
    value=0.0,
    step=0.01
)

ship_mode_input = st.selectbox(
    "Ship Mode",
    ["First Class", "Second Class", "Standard Class", "Same Day"]
)

segment_input = st.selectbox(
    "Segment",
    ["Consumer", "Corporate", "Home Office"]
)

region_input = st.selectbox(
    "Region",
    ["Central", "East", "South", "West"]
)

category_input = st.selectbox(
    "Category",
    ["Furniture", "Office Supplies", "Technology"]
)
sub_category_input = st.selectbox(
    "Sub-Category",
    sorted(df["Sub-Category"].unique())
)
if st.button("Predict Profit"):

    input_df = pd.DataFrame(
        0,
        index=[0],
        columns=model_features
    )

    today = datetime.today()

    input_df.loc[0, "Sales"] = sales_input
    input_df.loc[0, "Quantity"] = quantity_input
    input_df.loc[0, "Discount"] = discount_input

    input_df.loc[0, "Order_Year"] = today.year
    input_df.loc[0, "Order_Month"] = today.month
    input_df.loc[0, "Order_Day"] = today.day

    input_df.loc[0, "Delivery_Delay"] = 3
    input_df.loc[0, "Discount_Impact"] = sales_input * discount_input
    if ship_mode_input != "First Class":
        column_name = f"Ship Mode_{ship_mode_input}"
        if column_name in input_df.columns:
            input_df.loc[0, column_name] = 1
    if segment_input != "Consumer":
        column_name = f"Segment_{segment_input}"
        if column_name in input_df.columns:
            input_df.loc[0, column_name] = 1
    if segment_input != "Consumer":
        column_name = f"Segment_{segment_input}"
        if column_name in input_df.columns:
            input_df.loc[0, column_name] = 1
    if region_input != "Central":
        column_name = f"Region_{region_input}"
        if column_name in input_df.columns:
            input_df.loc[0, column_name] = 1
    if sub_category_input != "Accessories":
        column_name = f"Sub-Category_{sub_category_input}"
        if column_name in input_df.columns:
            input_df.loc[0, column_name] = 1
    prediction = model.predict(input_df)

    st.success(f"💰 Predicted Profit: ${prediction[0]:.2f}")
                