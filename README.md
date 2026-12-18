# 📈 Predictive Analytics Using Historical Data

## 📌 Project Overview

This project demonstrates how historical sales data can be used to build a predictive analytics model for forecasting future sales trends. The workflow includes data preprocessing, feature engineering, exploratory data analysis (EDA), machine learning model training, model evaluation, and future sales prediction.

---

## 🎯 Objectives

- Build a predictive model using historical sales data.
- Perform data cleaning and preprocessing.
- Engineer useful features from the date column.
- Analyze historical sales trends using visualizations.
- Evaluate the performance of the prediction model.
- Forecast future sales using the trained model.

---

## 📂 Dataset

**Dataset Used:** Store Sales Time Series Forecasting (Kaggle)

The dataset contains historical sales information with the following important features:

- Date
- Store Number
- Product Family
- Sales
- Promotions

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Jupyter Notebook
- VS Code

---

## 📊 Project Workflow

### 1. Data Loading
- Loaded historical sales dataset.

### 2. Data Preprocessing
- Removed duplicate records.
- Checked for missing values.
- Converted the date column to datetime format.

### 3. Feature Engineering
Created new features:
- Year
- Month
- Day
- Day of Week
- Week of Year

### 4. Exploratory Data Analysis (EDA)
- Sales distribution
- Daily sales trend
- Monthly sales trend
- Correlation analysis
- Outlier detection

### 5. Model Preparation
- Encoded categorical variables.
- Selected input features and target variable.
- Split the dataset into training and testing sets.

### 6. Model Training
- Trained a Linear Regression model.

### 7. Model Evaluation
Evaluation metrics:
- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

### 8. Future Prediction
Generated future sales predictions using the trained model.

---

## 📁 Project Structure

```text
Predictive-Analytics-Using-Historical-Data/
│
├── data/
├── images/
├── models/
├── notebooks/
├── reports/
├── src/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 📷 Project Outputs

The project generates:

- Daily Sales Trend
- Monthly Sales Analysis
- Sales Distribution
- Correlation Matrix
- Sales Box Plot
- Actual vs Predicted Sales Plot

---

## 🚀 How to Run

1. Clone the repository.
2. Install the required libraries.

```bash
pip install -r requirements.txt
```

3. Open the notebook in the `notebooks` folder.
4. Run all cells from top to bottom.
5. View the generated plots and prediction results.

---

## 📌 Future Improvements

- Use Random Forest Regressor
- Use XGBoost
- Use ARIMA for time-series forecasting
- Use Prophet for advanced forecasting
- Deploy the model using Streamlit or Flask

---

## 👩‍💻 Author

**Shweta Kokate**

Artificial Intelligence and Data Science Engineering Student
