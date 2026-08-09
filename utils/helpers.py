"""
helpers.py
----------
Generic reusable utility functions.
Currently contains placeholder data generators to demonstrate dashboard 
functionality without needing actual datasets yet.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_mock_timeseries(days: int = 30) -> pd.DataFrame:
    """
    Generates a mock time-series dataset for dashboard visualizations.
    Demonstrates Pandas and NumPy usage.
    
    Args:
        days (int): Number of historical days to generate data for.
        
    Returns:
        pd.DataFrame: A DataFrame containing dates and simulated metrics.
    """
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Generate random walk data for realism
    np.random.seed(42)  # Seed for reproducible placeholder data
    accuracy = np.clip(np.random.normal(85, 5, len(date_range)), 0, 100)
    loss = np.clip(np.random.normal(0.4, 0.1, len(date_range)), 0, 1)
    
    df = pd.DataFrame({
        "Date": date_range,
        "Model Accuracy (%)": accuracy,
        "Training Loss": loss,
        "Active Users": np.random.randint(100, 1000, len(date_range))
    })
    
    return df

def generate_mock_categorical() -> pd.DataFrame:
    """Generates mock categorical data for pie/bar charts."""
    categories = ["Walking", "Running", "Sitting", "Standing", "Laying"]
    values = [35, 20, 25, 15, 5]
    
    return pd.DataFrame({
        "Activity": categories,
        "Distribution (%)": values
    })