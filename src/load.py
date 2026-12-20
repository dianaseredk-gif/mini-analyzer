"""Загрузка и очистка CSV."""
import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Читает CSV в DataFrame."""
    return pd.read_csv(path)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Удаляет пропуски и дубликаты."""
    return df.dropna().drop_duplicates()
