"""
Tests for utility functions
"""

import pytest
import pandas as pd
import numpy as np
from datetime import datetime, timedelta


def test_date_range_generation():
    """Test generating date ranges"""
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2020, 1, 10)
    
    date_range = pd.date_range(start=start_date, end=end_date)
    assert len(date_range) == 10


def test_train_test_split():
    """Test splitting data into train and test sets"""
    df = pd.DataFrame({
        'value': range(100)
    })
    
    train_size = int(0.8 * len(df))
    train = df[:train_size]
    test = df[train_size:]
    
    assert len(train) == 80
    assert len(test) == 20


def test_percentage_calculation():
    """Test calculating percentage change"""
    old_value = 100
    new_value = 120
    
    percentage_change = ((new_value - old_value) / old_value) * 100
    assert percentage_change == 20.0


def test_moving_average():
    """Test calculating moving average"""
    data = pd.Series([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    window = 3
    
    ma = data.rolling(window=window).mean()
    assert len(ma) == len(data)
    assert ma.iloc[2] == 2.0  # (1+2+3)/3


def test_data_aggregation():
    """Test aggregating data by period"""
    df = pd.DataFrame({
        'date': pd.date_range('2020-01-01', periods=10),
        'value': range(10)
    })
    
    df['month'] = df['date'].dt.month
    monthly_sum = df.groupby('month')['value'].sum()
    
    assert len(monthly_sum) > 0


def test_normalize_data():
    """Test normalizing data to 0-1 range"""
    data = np.array([10, 20, 30, 40, 50])
    
    normalized = (data - data.min()) / (data.max() - data.min())
    
    assert normalized.min() == 0.0
    assert normalized.max() == 1.0
