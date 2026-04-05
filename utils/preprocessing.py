"""
Data Preprocessing Utilities

TODO: Add helper functions for cleaning and transforming grocery data.
"""

import pandas as pd


def load_and_clean(filepath: str) -> pd.DataFrame:
    """Load CSV and perform basic cleaning."""
    df = pd.read_csv(filepath)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date')
    return df


def get_product_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Get summary statistics per product."""
    return df.groupby('product').agg(
        avg_daily_sales=('quantity_sold', 'mean'),
        avg_daily_waste=('quantity_wasted', 'mean'),
        waste_rate=('quantity_wasted', lambda x: x.sum() / df.loc[x.index, 'quantity_sold'].sum()),
        avg_price=('price', 'mean'),
    ).round(2)
