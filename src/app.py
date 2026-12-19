import numpy as np
import pandas as pd
import streamlit as st


def read_predictions(file):
    data = pd.read_csv(file)
    if "prediction" not in data.columns:
        raise ValueError("В CSV нужен столбец prediction")

    predictions = pd.to_numeric(data["prediction"], errors="coerce")
    if predictions.empty:
        raise ValueError("В CSV нет предсказаний")
    if predictions.isna().any() or not np.isfinite(predictions).all():
        raise ValueError("Столбец prediction должен содержать только числа")
    return predictions


def main():
    st.title("Анализ предсказаний")
    st.write("Загрузите CSV со столбцом `prediction`.")

    base_file = st.file_uploader("Базовая выборка", type="csv")
    new_file = st.file_uploader("Новая выборка", type="csv")

    files = {"Базовая": base_file, "Новая": new_file}
    predictions = {}
    for name, file in files.items():
        if file is not None:
            try:
                predictions[name] = read_predictions(file)
            except (ValueError, UnicodeDecodeError, pd.errors.ParserError) as error:
                st.error(f"{name} выборка: {error}")

    if not predictions:
        st.info("Загрузите хотя бы одну выборку.")
        return

    st.subheader("Статистика")
    statistics = pd.DataFrame({
        name: {
            "Число объектов": len(values),
            "Среднее": values.mean(),
            "Медиана": values.median(),
            "Стандартное отклонение": values.std(ddof=0),
            "Минимум": values.min(),
            "Максимум": values.max(),
        }
        for name, values in predictions.items()
    })
    if len(predictions) == 2:
        statistics["Разница (новая - базовая)"] = statistics["Новая"] - statistics["Базовая"]
    st.dataframe(statistics.round(2))

    st.subheader("Распределение предсказаний")
    all_predictions = np.concatenate([values.to_numpy() for values in predictions.values()])
    bins = np.histogram_bin_edges(all_predictions, bins=20)
    histogram = []
    for name, values in predictions.items():
        counts, _ = np.histogram(values, bins=bins)
        histogram.append(pd.DataFrame({
            "start": bins[:-1],
            "end": bins[1:],
            "center": (bins[:-1] + bins[1:]) / 2,
            "share": counts / len(values) * 100,
            "sample": name,
        }))
    histogram = pd.concat(histogram, ignore_index=True)
    st.vega_lite_chart(histogram, {
        "mark": {"type": "line", "interpolate": "monotone", "strokeWidth": 3, "point": {"filled": True, "size": 30}},
        "encoding": {
            "x": {"field": "center", "type": "quantitative", "title": "Предсказанная цена", "axis": {"tickCount": 7}},
            "y": {"field": "share", "type": "quantitative", "title": "Доля объектов, %"},
            "color": {"field": "sample", "type": "nominal", "title": "Выборка"},
            "tooltip": [
                {"field": "sample", "type": "nominal", "title": "Выборка"},
                {"field": "start", "type": "quantitative", "title": "От", "format": ".2f"},
                {"field": "end", "type": "quantitative", "title": "До", "format": ".2f"},
                {"field": "share", "type": "quantitative", "title": "Доля, %", "format": ".2f"},
            ],
        },
    })

    st.subheader("Перцентили предсказаний")
    percentiles = np.arange(0, 101, 10)
    quantiles = pd.DataFrame({
        name: np.percentile(values, percentiles)
        for name, values in predictions.items()
    }, index=percentiles)
    st.line_chart(quantiles, x_label="Перцентиль, %", y_label="Предсказание")


if __name__ == "__main__":
    main()
