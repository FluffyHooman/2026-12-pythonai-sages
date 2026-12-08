import csv
import io
from datetime import datetime
from decimal import Decimal
from urllib.request import urlopen


DATA_URL = "https://python3.info/_static/phones-pl.csv"


def analyze_monthly_duration(url: str = DATA_URL) -> dict[str, Decimal]:
    """Return total call duration for each billing period."""
    with urlopen(url, timeout=30) as response:
        text = io.TextIOWrapper(response, encoding="utf-8-sig", newline="")
        reader = csv.DictReader(text)

        totals: dict[str, Decimal] = {}
        for row in reader:
            month = datetime.fromisoformat(row["datetime"].strip()).strftime("%Y-%m")
            duration_text = (row.get("duration") or "").strip()
            if not duration_text:
                continue

            totals[month] = totals.get(month, Decimal("0")) + Decimal(duration_text)

    return dict(sorted(totals.items()))


def main() -> None:
    totals = analyze_monthly_duration()
    for period, duration in totals.items():
        print(f"{period}: {duration:f}")


if __name__ == "__main__":
    main()
