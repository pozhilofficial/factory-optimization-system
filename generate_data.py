import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Create data folder if not exists
os.makedirs("data", exist_ok=True)

# Sample values
products = [
    "Wonka Bar Milk Chocolate",
    "Wonka Bar Fudge Mallows",
    "Nerds",
    "Fun Dip",
    "Laffy Taffy"
]

regions = ["West", "East", "Central"]
ship_modes = ["Standard", "Express"]

data = []

# Generate 1000 rows
for i in range(1000):

    order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 100))
    
    ship_delay = random.randint(2, 7)
    ship_date = order_date + timedelta(days=ship_delay)

    units = random.randint(5, 100)
    price_per_unit = random.randint(5, 10)
    
    sales = units * price_per_unit
    cost = sales * 0.6

    data.append([
        i,
        f"ORD{i}",
        order_date.strftime("%Y-%m-%d"),
        ship_date.strftime("%Y-%m-%d"),
        random.choice(ship_modes),
        random.choice(regions),
        random.choice(products),
        units,
        sales,
        cost
    ])

# Create DataFrame
df = pd.DataFrame(data, columns=[
    "Row ID",
    "Order ID",
    "Order Date",
    "Ship Date",
    "Ship Mode",
    "Region",
    "Product Name",
    "Units",
    "Sales",
    "Cost"
])

# Save CSV
file_path = "data/orders.csv"
df.to_csv(file_path, index=False)

print("✅ Dataset created successfully!")
print("📁 Location:", file_path)
print("📊 Shape:", df.shape)