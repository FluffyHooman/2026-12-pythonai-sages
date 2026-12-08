import csv
from pathlib import Path

import matplotlib.pyplot as plt


DATA_FILE = Path(__file__).with_name("data.csv")


def main() -> None:
    with DATA_FILE.open(encoding="utf-8", newline="") as file:
        countries = [
            {"country": row["country"], "percapita": float(row["percapita"])}
            for row in csv.DictReader(file)
        ]

    top_ten = sorted(countries, key=lambda row: row["percapita"], reverse=True)[:10]
    if len(top_ten) < 10:
        raise ValueError(f"Expected at least 10 countries in {DATA_FILE}")

    names = [row["country"] for row in top_ten]
    values = [row["percapita"] for row in top_ten]
    mean_value = sum(values) / len(values)

    figure, axis = plt.subplots(figsize=(11, 6))
    bars = axis.barh(names, values, label="PKB per capita")
    axis.invert_yaxis()
    axis.set_xlim(0, max(values) * 1.4)
    axis.set_xlabel("PKB per capita (USD)")
    axis.set_ylabel("Kraj")
    axis.set_title("Top 10 krajów według PKB per capita")
    axis.bar_label(bars, labels=[f"${value:,.0f}" for value in values], padding=4)
    axis.axvline(
        mean_value,
        color="red",
        linestyle="--",
        label=f"Średnia (top 10): ${mean_value:,.0f}",
    )
    axis.legend(loc="lower right")

    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()