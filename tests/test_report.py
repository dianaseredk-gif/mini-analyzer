import pandas as pd
from src.report import make_plot, text_report


def test_text_report_contains_values():
    st = {"count": 3, "mean": 20.0, "min": 10, "max": 30}
    text = text_report(st, "temperature")
    assert "temperature" in text
    assert "20.0" in text
    assert "Количество: 3" in text


def test_make_plot_creates_file(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    df = pd.DataFrame({"temperature": [1, 2, 3, 2, 1]})
    path = make_plot(df, "temperature")
    assert (tmp_path / path).exists()
