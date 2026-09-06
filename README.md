# 📊 Superstore Data Science Project

An end-to-end Data Science project built using Python, Pandas, Scikit-learn, and Streamlit.

This project analyzes Superstore sales data, performs feature engineering, trains a Machine Learning model to predict profit, and presents business insights through an interactive Streamlit dashboard.

## 📌 Project Overview

The Superstore Data Science Project is an end-to-end data analytics and machine learning project developed to analyze retail sales data and predict product profit.

The project includes data cleaning, exploratory data analysis (EDA), feature engineering, machine learning model development, model evaluation, and deployment using an interactive Streamlit dashboard.

The dashboard allows users to explore sales performance through filters, view business insights, visualize trends, and predict profit using a trained Random Forest Regression model.
---

# 📷 Dashboard Preview

## 🏠 Home Dashboard

![Home Dashboard](assets/dashboard_home.png)

---

## 🎛 Interactive Filters

![Interactive Filters](assets/dashboard_filters.png)

---

## 📊 Business Charts

![Business Charts](assets/dashboard_chart1.png)

---

## 🤖 Profit Prediction

![Profit Prediction](assets/model_prediction.png)

---

## ✨ Project Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Random Forest Regression Model
- Model Evaluation using MAE and R² Score
- Model Saving and Loading using Joblib
- Interactive Streamlit Dashboard
- Category, Region, and Segment Filters
- KPI Cards (Sales, Profit, Orders)
- Business Insights
- Sales and Profit Visualizations
- Profit Prediction using Machine Learning
- Professional Project Structure
## 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Pandas | Data Cleaning and Analysis |
| NumPy | Numerical Operations |
| Matplotlib | Data Visualization |
| Scikit-learn | Machine Learning |
| Joblib | Model Saving and Loading |
| Streamlit | Interactive Dashboard |
| Git | Version Control |
| GitHub | Project Hosting |

## 📁 Project Structure

```text
Superstore_DataScience_Project/
│
├── Data/
│   ├── Sample_Superstore_Cleaned.csv
│   └── processed/
│       └── superstore_final.csv
│
├── dashboard/
│   └── app.py
│
├── models/
│   ├── superstore_profit_model.pkl
│   └── model_features.pkl
│
├── reports/
│
├── src/
│   ├── 01_load_data.py
│   ├── 02_eda.py
│   ├── 03_feature_engineering.py
│   ├── 04_model_training.py
│   └── 05_model_testing.py
│
├── requirements.txt
└── README.md

```

## 📂 Dataset Information

The project uses the **Sample Superstore** dataset, which contains retail sales transactions from a fictional superstore.

### Dataset Summary

- **Rows:** 9,994
- **Columns:** 21 (Original Dataset)
- **Target Variable:** Profit

### Important Features

- Sales
- Quantity
- Discount
- Category
- Sub-Category
- Region
- Segment
- Ship Mode
- Order Date
- Ship Date

### Feature Engineering

The following new features were created to improve machine learning performance:

- Order_Year
- Order_Month
- Order_Day
- Delivery_Delay
- Profit_Margin
- Discount_Impact

## ⚙️ Project Workflow

The project was completed using the following workflow:

1. Data Collection
   - Loaded the Superstore dataset into Python using Pandas.

2. Data Cleaning
   - Removed unnecessary columns.
   - Checked for missing values.
   - Converted date columns into datetime format.

3. Exploratory Data Analysis (EDA)
   - Analyzed sales, profit, discounts, and regional performance.
   - Created visualizations to identify business trends.

4. Feature Engineering
   - Created new features such as:
     - Order_Year
     - Order_Month
     - Order_Day
     - Delivery_Delay
     - Profit_Margin
     - Discount_Impact

5. Machine Learning
   - Selected Profit as the target variable.
   - Encoded categorical features using One-Hot Encoding.
   - Split the data into training and testing datasets.
   - Trained a Random Forest Regressor model.

6. Model Evaluation
   - Evaluated the model using:
     - Mean Absolute Error (MAE)
     - R² Score

7. Model Deployment
   - Saved the trained model using Joblib.
   - Loaded the saved model into a Streamlit dashboard.

8. Interactive Dashboard
   - Added filters for Category, Region, and Segment.
   - Displayed KPI cards.
   - Created interactive charts.
   - Added Business Insights.
   - Built a Profit Prediction form using the trained ML model.

   ## 🤖 Machine Learning Model

### Algorithm Used

- Random Forest Regressor

### Target Variable

- Profit

### Model Evaluation

The model was evaluated using the following metrics:

- Mean Absolute Error (MAE): **32.34**
- R² Score: **0.5351**

### Model Files

- Trained Model:
  - `models/superstore_profit_model.pkl`

- Feature List:
  - `models/model_features.pkl`

The trained model is loaded into the Streamlit dashboard to predict the expected profit for new sales records.
## 📊 Streamlit Dashboard Features

The project includes an interactive Streamlit dashboard that allows users to explore the dataset and make machine learning predictions.

### Dashboard Features

- Interactive Sidebar Filters
  - Category
  - Region
  - Segment

- Key Performance Indicators (KPIs)
  - Total Sales
  - Total Profit
  - Total Orders

- Data Preview
  - Displays the filtered dataset

- Interactive Charts
  - Sales by Category
  - Sales by Region
  - Monthly Sales Trend
  - Profit by Category

- Business Insights
  - Displays insights based on selected filters

- Machine Learning Prediction
  - Predicts expected profit using the trained Random Forest Regression model

 ## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Superstore-DataScience-Project.git
```

### 2. Navigate to the Project Folder

```bash
cd Superstore-DataScience-Project
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open automatically in your web browser.

## 💡 Business Insights

Some key business insights identified from the analysis include:

- Technology category generated the highest sales among all categories.
- Discounts had a significant impact on overall profit.
- Sales performance varied across different regions.
- Monthly sales trends helped identify seasonal business patterns.
- Interactive dashboard filters allow users to analyze sales and profit by Category, Region, and Segment.

## 🔮 Future Improvements

The following enhancements can be added in future versions of this project:

- Deploy the dashboard on Streamlit Community Cloud.
- Add more interactive visualizations using Plotly.
- Improve the machine learning model using Hyperparameter Tuning.
- Add additional business KPIs and advanced analytics.
- Connect the dashboard to a live database.
- Implement user authentication for secure dashboard access.

## 👩‍💻 Author

**Name:** Ramya panner selvam

**Project:** Superstore Data Science Project

**Role:** Data Science Portfolio Project

### Skills Demonstrated

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit
- Machine Learning
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Model Evaluation
- Git & GitHub

---

Thank you for exploring this project! ⭐
