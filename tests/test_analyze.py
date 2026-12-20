import pandas as pd
import pytest
from src.analyze import basic_stats


def test_basic_stats_simple():
    df = pd.DataFrame({"temperature": [10, 20, 30]})
    st = basic_stats(df, "temperature")
    assert st["count"] == 3
    assert st["mean"] == 20.0
    assert st["min"] == 10
    assert st["max"] == 30


def test_basic_stats_missing_column():
    with pytest.raises(KeyError):
        basic_stats(pd.DataFrame({"x": [1, 2]}), "y")
