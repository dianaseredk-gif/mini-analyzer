"""Текстовый отчёт и график."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def text_report(stats: dict, column: str) -> str:
    """Формирует текстовый отчёт по статистике."""
    return (
        f"Статистика по столбцу '{column}':\n"
        f"  Количество: {stats['count']}\n"
        f"  Среднее:    {stats['mean']}\n"
        f"  Минимум:    {stats['min']}\n"
        f"  Максимум:   {stats['max']}"
    )


def make_plot(df, column: str) -> str:
    """Строит гистограмму и сохраняет в output/distribution.png."""
    os.makedirs("output", exist_ok=True)
    path = "output/distribution.png"
    df[column].hist()
    plt.title(f"Распределение: {column}")
    plt.xlabel(column)
    plt.ylabel("Частота")
    plt.savefig(path)
    plt.close()
    return path
