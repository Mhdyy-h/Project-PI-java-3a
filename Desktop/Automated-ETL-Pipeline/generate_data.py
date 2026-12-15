
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible random generator
rng = np.random.default_rng(42)

# Project paths
BASE_DIR = Path(__file__).resolve().parent
SOURCE_DIR = BASE_DIR / "data" / "source"
SOURCE_DIR.mkdir(parents=True, exist_ok=True)

# Product catalogue
products = {
    "Laptop": ("Electronics", 1200, 800),
    "Smartphone": ("Electronics", 800, 500),
    "Headphones": ("Electronics", 120, 60),
    "Keyboard": ("Accessories", 75, 35),
    "Mouse": ("Accessories", 40, 18),
    "Monitor": ("Electronics", 300, 180),
    "Office Chair": ("Furniture", 250, 140),
    "Desk": ("Furniture", 400, 230),
    "Notebook": ("Stationery", 8, 3),
    "Pen Set": ("Stationery", 15, 6)
}

regions = ["North", "South", "East", "West", "Central"]

payment_methods = [
    "Credit Card",
    "Cash",
    "Bank Transfer",
    "PayPal"
]

rows = []

for i in range(1, 501):

    product = rng.choice(list(products.keys()))

    category, unit_price, unit_cost = products[product]

    quantity = int(rng.integers(1, 6))

    discount = float(rng.choice([0, 0.05, 0.10, 0.15]))

    rows.append({
        "order_id": f"CSV-{i:05d}",
        "order_date": pd.Timestamp("2024-01-01")
            + pd.Timedelta(days=int(rng.integers(0, 365))),
        "customer_id": int(rng.integers(1000, 1200)),
        "product": product,
        "category": category,
        "region": rng.choice(regions),
        "quantity": quantity,
        "unit_price": unit_price,
        "unit_cost": unit_cost,
        "discount": discount,
        "payment_method": rng.choice(payment_methods)
    })

df = pd.DataFrame(rows)

# Introduce missing values for cleaning practice
df.loc[5, "region"] = None
df.loc[20, "discount"] = None
df.loc[35, "payment_method"] = None

# Add 5 intentional duplicate rows
duplicates = df.sample(n=5, random_state=42)

df = pd.concat([df, duplicates], ignore_index=True)

output_path = SOURCE_DIR / "local_sales.csv"

df.to_csv(output_path, index=False)

print("Local sales dataset generated successfully!")
print(f"Total rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Saved to: {output_path}")
