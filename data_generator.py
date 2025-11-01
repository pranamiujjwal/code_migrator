import random
import numpy as np
import pandas as pd

# Seed for reproducibility
np.random.seed(42)

# Sample data sources
categories = ["Snacks", "Beverages", "Personal Care", "Household", "Dairy"]
product_names = [
    "Chips",
    "Soda",
    "Shampoo",
    "Detergent",
    "Butter",
    "Juice",
    "Cookies",
    "Soap",
    "Toothpaste",
    "Milk",
]

# Generate 100 records
num_records = 1000
data = {
    "product_id": np.arange(1, num_records + 1),
    "product_name": [random.choice(product_names) for _ in range(num_records)],
    "category": [random.choice(categories) for _ in range(num_records)],
    "units_sold": np.random.randint(10, 1000, num_records),
    "weight_kg": np.round(np.random.uniform(0.05, 5.0, num_records), 6),
    "price_usd": np.round(np.random.uniform(0.5, 50.0, num_records), 6),
}

# Add computed revenue
data["revenue"] = np.round(data["units_sold"] * data["price_usd"], 6)

# Create DataFrame
df = pd.DataFrame(data)

df.to_csv("data.csv", index=False)
