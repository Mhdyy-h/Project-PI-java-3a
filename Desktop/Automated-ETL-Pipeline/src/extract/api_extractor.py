
import requests
import pandas as pd
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

RAW_DIR = BASE_DIR / "data" / "raw"


def extract_api_sales():

    print("Extracting sales from API...")

    RAW_DIR.mkdir(parents=True, exist_ok=True)

    url = "https://dummyjson.com/carts"

    response = requests.get(
        url,
        params={"limit": 100},
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    carts = data.get("carts", [])

    if not carts:
        raise ValueError("API returned no carts.")

    rows = []

    regions = [
        "North",
        "South",
        "East",
        "West",
        "Central"
    ]

    payment_methods = [
        "Credit Card",
        "Cash",
        "Bank Transfer",
        "PayPal"
    ]

    for cart in carts:

        cart_id = cart["id"]
        customer_id = cart["userId"]

        # Generate consistent date from cart ID
        order_date = (
            pd.Timestamp("2024-01-01")
            + pd.Timedelta(days=cart_id % 365)
        )

        for item in cart["products"]:

            unit_price = float(item["price"])

            discount = (
                float(item.get("discountPercentage", 0))
                / 100
            )

            rows.append({

                "order_id": (
                    f"API-{cart_id}-{item['id']}"
                ),

                "order_date": order_date,

                "customer_id": customer_id,

                "product": item["title"],

                "category": "API Products",

                "region": regions[
                    customer_id % len(regions)
                ],

                "quantity": int(item["quantity"]),

                "unit_price": unit_price,

                "unit_cost": round(
                    unit_price * 0.65, 2
                ),

                "discount": discount,

                "payment_method": payment_methods[
                    customer_id % len(payment_methods)
                ]
            })

    df = pd.DataFrame(rows)

    output_path = RAW_DIR / "api_sales.csv"

    df.to_csv(output_path, index=False)

    print("API extraction completed!")
    print(f"Extracted records: {len(df)}")
    print(f"Saved to: {output_path}")

    return df
