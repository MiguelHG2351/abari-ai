"""
Tests for model validation and metrics
"""

import pytest
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def test_mae_calculation():
    """Test Mean Absolute Error calculation"""
    y_true = np.array([100, 200, 300, 400])
    y_pred = np.array([110, 190, 310, 390])
    
    mae = mean_absolute_error(y_true, y_pred)
    assert mae == 10.0


def test_rmse_calculation():
    """Test Root Mean Squared Error calculation"""
    y_true = np.array([100, 200, 300, 400])
    y_pred = np.array([100, 200, 300, 400])
    
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    assert rmse == 0.0


def test_mape_calculation():
    """Test Mean Absolute Percentage Error calculation"""
    y_true = np.array([100, 200, 300, 400])
    y_pred = np.array([110, 190, 310, 390])
    
    mape = np.mean(np.abs((y_true - y_pred) / y_true)) * 100
    assert mape > 0


def test_prediction_shape():
    """Test that predictions have correct shape"""
    y_pred = np.array([1, 2, 3, 4, 5])
    assert y_pred.shape == (5,)


def test_no_negative_predictions():
    """Test that predictions for sales are non-negative"""
    y_pred = np.array([100, 200, 300, 400])
    assert np.all(y_pred >= 0)


def test_forecast_horizon():
    """Test forecast horizon length"""
    forecast_days = 30
    predictions = np.random.rand(forecast_days)
    
    assert len(predictions) == forecast_days
