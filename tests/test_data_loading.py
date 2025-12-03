J"""
Tests for data loading functionality
"""

import pytest
import pandas as pd
from pathlib import Path


def test_data_directory_exists():
    """Test that data directory exists"""
    data_dir = Path(__file__).parent.parent / "data"
    assert data_dir.exists()


def test_csv_files_exist():
    """Test that required CSV files exist"""
    data_dir = Path(__file__).parent.parent / "data"
    ventas_file = data_dir / "ventas_2020_2025.csv"
    fecha_total_file = data_dir / "fecha,total.csv"
    
    assert ventas_file.exists(), "ventas_2020_2025.csv should exist"
    assert fecha_total_file.exists(), "fecha,total.csv should exist"


def test_load_ventas_data():
    """Test loading ventas data"""
    data_dir = Path(__file__).parent.parent / "data"
    ventas_file = data_dir / "ventas_2020_2025.csv"
    
    df = pd.read_csv(ventas_file)
    assert not df.empty, "DataFrame should not be empty"
    assert len(df) > 0, "Should have at least one row"


def test_data_has_required_columns():
    """Test that data has expected structure"""
    data_dir = Path(__file__).parent.parent / "data"
    ventas_file = data_dir / "ventas_2020_2025.csv"
    
    df = pd.read_csv(ventas_file)
    assert len(df.columns) > 0, "Should have at least one column"
