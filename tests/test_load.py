import pandas as pd
from src.load import clean, load_csv


def test_load_csv(tmp_path):
    p = tmp_path / "d.csv"
    p.write_text("a,b\n1,2\n3,4\n", encoding="utf-8")
    df = load_csv(str(p))
    assert list(df.columns) == ["a", "b"]
    assert len(df) == 2


def test_clean_removes_na_and_dupes():
    df = pd.DataFrame({"a": [1, 1, None, 2]})
    out = clean(df)
    assert len(out) == 2
    assert out["a"].tolist() == [1, 2]
