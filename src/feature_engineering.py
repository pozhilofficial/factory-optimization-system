from sklearn.preprocessing import LabelEncoder

def encode_features(df):
    le = LabelEncoder()

    df["Region"] = le.fit_transform(df["Region"])
    df["Ship Mode"] = le.fit_transform(df["Ship Mode"])
    df["Product Name"] = le.fit_transform(df["Product Name"])

    return df