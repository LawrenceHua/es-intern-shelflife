"""
Waste Risk Predictor

TODO: Implement a model that predicts which items are at risk of being wasted.

Factors to consider:
- Days since received
- Average shelf life for this product type
- Current stock level vs. predicted demand
- Storage temperature (if available)
- Historical waste rate for this product

Output a risk score: 0.0 (no risk) to 1.0 (will definitely be wasted)
"""

import pandas as pd
from sklearn.ensemble import RandomForestClassifier


class WastePredictor:
    def __init__(self):
        self.model = None
        # Average shelf life in days for common produce
        self.shelf_life = {
            "banana": 5, "apple": 14, "lettuce": 7,
            "tomato": 7, "avocado": 4, "strawberry": 3,
            "carrot": 21, "broccoli": 5, "pepper": 7,
            "orange": 14, "grape": 7, "cucumber": 5,
        }

    def calculate_risk(self, item: dict) -> float:
        """
        TODO: Calculate waste risk score for a single item.

        Args:
            item: dict with keys like 'product', 'days_in_store', 'quantity', 'predicted_demand'

        Returns:
            float: risk score 0.0 to 1.0
        """
        # YOUR CODE HERE
        return 0.0
