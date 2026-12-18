import joblib
import pandas as pd


# Load model

import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "linear_regression_model.pkl"
)

model = joblib.load(MODEL_PATH)


# New data for prediction

future_data = pd.DataFrame({

    "store_nbr":[1],

    "family":[0],

    "onpromotion":[5],

    "year":[2018],

    "month":[9],

    "day":[1],

    "day_of_week":[5]

})


# Prediction

prediction = model.predict(future_data)


print(
    "Predicted Sales:",
    prediction[0]
)