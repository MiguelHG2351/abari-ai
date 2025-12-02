"""
Tests for data preprocessing functions
"""

import pytest
import pandas as pd
import numpy as np


def test_remove_duplicates():
    """Test removing duplicate rows"""
    df = pd.DataFrame({
        'date': ['2020-01-01', '2020-01-01', '2020-01-02'],
        'value': [100, 100, 200]
    })
    
    df_clean = df.drop_duplicates()
    assert len(df_clean) == 2


def test_handle_missing_values():
    """Test handling missing values"""
    df = pd.DataFrame({
        'value': [1, 2, np.nan, 4, 5]
    })
    
    # Fill missing values with mean
    df_filled = df.fillna(df['value'].mean())
    assert df_filled['value'].isna().sum() == 0


def test_date_parsing():
    """Test date parsing functionality"""
    dates = pd.to_datetime(['2020-01-01', '2020-01-02', '2020-01-03'])
    assert len(dates) == 3
    assert dates.dtype == 'datetime64[ns]'


def test_data_type_conversion():
    """Test converting data types"""
    df = pd.DataFrame({
        'value': ['100', '200', '300']
    })
    
    df['value'] = df['value'].astype(int)
    assert df['value'].dtype == 'int64'


def test_outlier_detection():
    """Test basic outlier detection using IQR"""
    data = [1, 2, 3, 4, 5, 100]  # 100 is an outlier
    df = pd.DataFrame({'value': data})
    
    Q1 = df['value'].quantile(0.25)
    Q3 = df['value'].quantile(0.75)
    IQR = Q3 - Q1
    
    outliers = df[(df['value'] < Q1 - 1.5 * IQR) | (df['value'] > Q3 + 1.5 * IQR)]
    assert len(outliers) > 0
