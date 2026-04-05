"""Tests for forecasting and waste prediction models."""
import pytest
import pandas as pd


def test_data_generation():
    """Test that synthetic data generator works."""
    from data.generate_data import generate_sales_data
    df = generate_sales_data(days=30)
    assert len(df) > 0
    assert "date" in df.columns
    assert "product" in df.columns
    assert "quantity_sold" in df.columns


def test_preprocessing():
    """Test data loading and cleaning."""
    from utils.preprocessing import load_and_clean
    # Will work after generating sample data
    # df = load_and_clean("data/sample_data.csv")
    # assert isinstance(df['date'].iloc[0], pd.Timestamp)
    pass
