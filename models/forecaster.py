"""
Demand Forecasting Model

TODO: Implement demand forecasting using Prophet or scikit-learn.

Prophet is great for time series with seasonal patterns (like grocery demand).
Docs: https://facebook.github.io/prophet/

Steps:
1. Load historical sales data
2. Train a Prophet model (or use scikit-learn for simpler approaches)
3. Generate forecasts for the next 7-30 days
4. Return predictions with confidence intervals
"""

import pandas as pd
# from prophet import Prophet  # Uncomment when ready


class DemandForecaster:
    def __init__(self):
        self.model = None

    def train(self, data: pd.DataFrame):
        """
        TODO: Train the forecasting model.

        Args:
            data: DataFrame with columns ['date', 'product', 'quantity_sold']
        """
        # YOUR CODE HERE
        pass

    def predict(self, days_ahead: int = 7) -> pd.DataFrame:
        """
        TODO: Generate demand predictions.

        Args:
            days_ahead: Number of days to forecast

        Returns:
            DataFrame with columns ['date', 'predicted_demand', 'lower_bound', 'upper_bound']
        """
        # YOUR CODE HERE
        return pd.DataFrame()
