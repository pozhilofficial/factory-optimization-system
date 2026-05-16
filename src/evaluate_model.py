from sklearn.metrics import mean_absolute_error, r2_score
import joblib

model = joblib.load("models/model.pkl")

# Add evaluation logic here