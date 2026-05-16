import joblib

model = joblib.load("models/model.pkl")

factories = ["Lot's O Nuts","Wicked Choccy's","Sugar Shack"]

def simulate(units,sales,region,ship_mode):

    results = []

    for f in factories:
        pred = model.predict([[units,sales,region,ship_mode]])
        results.append((f,pred[0]))

    return results