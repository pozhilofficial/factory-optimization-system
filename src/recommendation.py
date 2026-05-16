import pandas as pd
from simulation import simulate

def recommend(units,sales,region,ship_mode):

    results = simulate(units,sales,region,ship_mode)

    df = pd.DataFrame(results,columns=["Factory","Lead Time"])

    df = df.sort_values("Lead Time")

    return df