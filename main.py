"""Точка входа: загрузка -> анализ -> отчёт и график."""
from src.analyze import basic_stats
from src.load import clean, load_csv
from src.report import make_plot, text_report


def run(path="data/sample.csv", column="temperature"):
    """Прогоняет весь конвейер обработки данных."""
    data = clean(load_csv(path))
    stats = basic_stats(data, column)
    print(text_report(stats, column))
    plot_path = make_plot(data, column)
    print(f"График сохранён: {plot_path}")


if __name__ == "__main__":
    run()
