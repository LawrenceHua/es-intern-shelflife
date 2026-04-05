"""
Synthetic Grocery Data Generator

Run this to create realistic-looking grocery store data for testing.
Usage: python3 data/generate_data.py
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

PRODUCTS = [
    {"name": "Banana", "category": "Fruit", "avg_price": 0.59, "shelf_life": 5},
    {"name": "Apple", "category": "Fruit", "avg_price": 1.29, "shelf_life": 14},
    {"name": "Lettuce", "category": "Vegetable", "avg_price": 2.49, "shelf_life": 7},
    {"name": "Tomato", "category": "Vegetable", "avg_price": 1.99, "shelf_life": 7},
    {"name": "Avocado", "category": "Fruit", "avg_price": 1.50, "shelf_life": 4},
    {"name": "Strawberry", "category": "Fruit", "avg_price": 3.99, "shelf_life": 3},
    {"name": "Carrot", "category": "Vegetable", "avg_price": 1.49, "shelf_life": 21},
    {"name": "Broccoli", "category": "Vegetable", "avg_price": 2.29, "shelf_life": 5},
    {"name": "Bell Pepper", "category": "Vegetable", "avg_price": 1.79, "shelf_life": 7},
    {"name": "Orange", "category": "Fruit", "avg_price": 0.89, "shelf_life": 14},
    {"name": "Grape", "category": "Fruit", "avg_price": 2.99, "shelf_life": 7},
    {"name": "Cucumber", "category": "Vegetable", "avg_price": 0.99, "shelf_life": 5},
]


def generate_sales_data(days: int = 180) -> pd.DataFrame:
    """Generate synthetic daily sales data for all products."""
    records = []
    start_date = datetime.now() - timedelta(days=days)

    for day in range(days):
        date = start_date + timedelta(days=day)
        day_of_week = date.weekday()

        for product in PRODUCTS:
            # Base demand with weekly seasonality
            base_demand = np.random.poisson(30)

            # Weekend boost
            if day_of_week >= 5:
                base_demand = int(base_demand * 1.4)

            # Random variation
            demand = max(0, base_demand + np.random.randint(-5, 5))

            # Waste (some percentage of stock not sold)
            waste_rate = np.random.uniform(0.02, 0.15)
            wasted = int(demand * waste_rate)

            records.append({
                "date": date.strftime("%Y-%m-%d"),
                "product": product["name"],
                "category": product["category"],
                "quantity_sold": demand,
                "quantity_wasted": wasted,
                "price": round(product["avg_price"] * np.random.uniform(0.9, 1.1), 2),
                "shelf_life_days": product["shelf_life"],
            })

    return pd.DataFrame(records)


if __name__ == "__main__":
    df = generate_sales_data()
    df.to_csv("data/sample_data.csv", index=False)
    print(f"Generated {len(df)} rows of synthetic data")
    print(f"Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"Products: {df['product'].nunique()}")
    print(f"\nSample:\n{df.head(10)}")
