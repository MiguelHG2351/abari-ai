"""
Tests for Prophet model functionality
"""

import pytest
import pandas as pd
from prophet import Prophet


def test_prophet_initialization():
    """Test Prophet model initialization"""
    model = Prophet()
    assert model is not None


def test_prophet_dataframe_format():
    """Test Prophet requires correct DataFrame format (ds, y columns)"""
    df = pd.DataFrame({
        'ds': pd.date_range('2020-01-01', periods=100),
        'y': range(100)
    })
    
    assert 'ds' in df.columns
    assert 'y' in df.columns


def test_prophet_fit():
    """Test fitting Prophet model"""
    df = pd.DataFrame({
        'ds': pd.date_range('2020-01-01', periods=100),
        'y': range(100)
    })
    
    model = Prophet()
    model.fit(df)
    assert model is not None


def test_prophet_predict():
    """Test Prophet prediction"""
    df = pd.DataFrame({
        'ds': pd.date_range('2020-01-01', periods=100),
        'y': range(100)
    })
    
    model = Prophet()
    model.fit(df)
    
    future = model.make_future_dataframe(periods=30)
    forecast = model.predict(future)
    
    assert 'yhat' in forecast.columns
    assert len(forecast) == 130  # 100 historical + 30 future


def test_prophet_forecast_components():
    """Test Prophet forecast has expected components"""
    df = pd.DataFrame({
        'ds': pd.date_range('2020-01-01', periods=100),
        'y': range(100)
    })
    
    model = Prophet()
    model.fit(df)
    
    future = model.make_future_dataframe(periods=10)
    forecast = model.predict(future)
    
    expected_columns = ['yhat', 'yhat_lower', 'yhat_upper']
    for col in expected_columns:
        assert col in forecast.columns
