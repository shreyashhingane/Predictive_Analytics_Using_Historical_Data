import pandas as pd
import os
from sklearn.preprocessing import LabelEncoder


def preprocess_data():

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    DATA_PATH = os.path.join(BASE_DIR, "data", "train.csv")

    df = pd.read_csv(DATA_PATH)

    df = df.drop_duplicates()

    df["date"] = pd.to_datetime(df["date"])

    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month
    df["day"] = df["date"].dt.day
    df["day_of_week"] = df["date"].dt.dayofweek

    encoder = LabelEncoder()

    df["family"] = encoder.fit_transform(df["family"])

    return df