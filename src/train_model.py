from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

from preprocess import load_data
from feature_engineering import encode_features

df = load_data()
df = encode_features(df)

X = df[["Units","Sales","Region","Ship Mode"]]
y = df["Lead Time"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train,y_train)

joblib.dump(model,"models/model.pkl")
print("Model Saved")