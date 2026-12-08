import csv
import io
import statistics
from collections import Counter, defaultdict
from dataclasses import dataclass
from urllib.request import urlopen


DATA_URL = "https://python3.info/_static/cars.csv"


@dataclass(frozen=True)
class Vehicle:
    distance: int
    consumption: int
    status: str
    type: str


def load_data() -> list[Vehicle]:
    with urlopen(DATA_URL, timeout=30) as response:
        text = io.TextIOWrapper(response, encoding="utf-8", newline="")
        reader = csv.DictReader(text)
        required_columns = {"distance", "consumption", "status", "type"}
        if not required_columns.issubset(reader.fieldnames or []):
            raise ValueError(f"Dataset must contain columns: {required_columns}")

        vehicles = [
            Vehicle(
                distance=int(row["distance"]),
                consumption=int(row["consumption"]),
                status=row["status"],
                type=row["type"],
            )
            for row in reader
        ]

    if not vehicles:
        raise ValueError("Dataset contains no vehicles")
    return vehicles


def print_group_summary(
    vehicles: list[Vehicle], group_by: str, metric: str, title: str
) -> None:
    groups: dict[str, list[int]] = defaultdict(list)
    for vehicle in vehicles:
        groups[getattr(vehicle, group_by)].append(getattr(vehicle, metric))

    print(f"\n{title}")
    for name, values in sorted(groups.items()):
        print(
            f"- {name} (n={len(values)}): "
            f"średnio {statistics.mean(values):,.2f}"
        )


def main() -> None:
    vehicles = load_data()
    distances = [vehicle.distance for vehicle in vehicles]
    consumptions = [vehicle.consumption for vehicle in vehicles]
    correlation = statistics.correlation(distances, consumptions)

    print(f"Liczba pojazdów: {len(vehicles):,}")
    print(
        "Przebieg: "
        f"średnia {statistics.mean(distances):,.0f}, "
        f"mediana {statistics.median(distances):,.0f}, "
        f"zakres {min(distances):,}–{max(distances):,}"
    )
    print(
        "Zużycie: "
        f"średnia {statistics.mean(consumptions):.2f}, "
        f"mediana {statistics.median(consumptions):.2f}, "
        f"zakres {min(consumptions)}–{max(consumptions)}"
    )

    for label, values in (
        ("Status pojazdu", Counter(vehicle.status for vehicle in vehicles)),
        ("Typ pojazdu", Counter(vehicle.type for vehicle in vehicles)),
    ):
        print(f"\n{label}:")
        for name, count in sorted(values.items()):
            print(f"- {name}: {count:,}")

    print_group_summary(
        vehicles, "type", "consumption", "Średnie zużycie według typu:"
    )
    print_group_summary(
        vehicles, "status", "distance", "Średni przebieg według statusu:"
    )

    print(f"\nKorelacja przebiegu i zużycia (Pearsona): {correlation:.3f}")
    if abs(correlation) < 0.1:
        print(
            "W tych danych nie widać liniowej zależności "
            "między przebiegiem a zużyciem."
        )
    elif correlation > 0:
        print("Większemu przebiegowi towarzyszy tendencja do wyższego zużycia.")
    else:
        print("Większemu przebiegowi towarzyszy tendencja do niższego zużycia.")

    status_counts = Counter(vehicle.status for vehicle in vehicles)
    rare_statuses = [status for status, count in status_counts.items() if count == 1]
    if rare_statuses:
        print(
            "Uwaga: pojedyncze obserwacje dla statusu "
            f"{', '.join(sorted(rare_statuses))} nie pozwalają na wiarygodne "
            "porównanie tej grupy."
        )


if __name__ == "__main__":
    main()