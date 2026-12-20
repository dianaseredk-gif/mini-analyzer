import pandas as pd
from src.analyze import basic_stats


def test_basic_stats():
    df = pd.DataFrame({"temperature": [10, 20, 30]})
    st = basic_stats(df, "temperature")
    assert st["count"] == 3
    assert st["mean"] == 20.0
    assert st["min"] == 10
    assert st["max"] == 30
