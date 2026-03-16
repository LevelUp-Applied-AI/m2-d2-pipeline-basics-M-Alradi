"""
Module 2 — Drill 2: Learner Test File

Write your two pytest test functions below.
The autograder will run these as part of the CI check.
"""

import pandas as pd
import numpy as np
import pandas.testing as pdt
from drill_functions import clean_column, compute_revenue


def test_clean_column():
    # Create a pd.Series with at least one NaN value
    series = pd.Series([10, 20, np.nan, 40])

    # Call clean_column()
    result = clean_column(series)

    # Assert no NaN values remain
    assert result.isna().sum() == 0

    # Assert the NaN was filled with the correct median
    expected_median = series.median()
    assert result.iloc[2] == expected_median

def test_compute_revenue():
    # Create two small Series
    quantity = pd.Series([2, 3, 4])
    price = pd.Series([10, 5, 2])

    # Call compute_revenue()
    result = compute_revenue(quantity, price)

    # Expected element-wise product
    expected = pd.Series([20, 15, 8])

    # Assert the result matches expected
    pdt.assert_series_equal(result, expected)