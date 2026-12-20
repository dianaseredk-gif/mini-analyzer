"""Расчёт базовой статистики."""
import pandas as pd


def basic_stats(df: pd.DataFrame, column: str) -> dict:
    """Возвращает count, mean, min, max по столбцу."""
    s = df[column]
    return {
        "count": int(s.count()),
        "mean": round(float(s.mean()), 2),
        "min": float(s.min()),
        "max": float(s.max()),
    }
