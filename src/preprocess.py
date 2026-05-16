import pandas as pd

def load_data():
    df = pd.read_csv("data/orders.csv")

    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    df["Lead Time"] = (df["Ship Date"] - df["Order Date"]).dt.days

    df["Profit"] = df["Sales"] - df["Cost"]

    df.dropna(inplace=True)

    return df