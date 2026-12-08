import csv
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen


GDP_URL = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
POPULATION_URL = (
    "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"
)
OUTPUT_FILE = "gdp.csv"


class WikipediaTableParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tables: list[list[list[str]]] = []
        self._table: list[list[str]] | None = None
        self._row: list[str] | None = None
        self._cell: list[str] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "table":
            self._table = []
        elif tag == "tr" and self._table is not None:
            self._row = []
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []

    def handle_data(self, data: str) -> None:
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag in ("td", "th") and self._cell is not None:
            assert self._row is not None
            text = " ".join("".join(self._cell).split())
            self._row.append(text)
            self._cell = None
        elif tag == "tr" and self._row is not None:
            assert self._table is not None
            self._table.append(self._row)
            self._row = None
        elif tag == "table" and self._table is not None:
            self.tables.append(self._table)
            self._table = None


def fetch_tables(url: str) -> list[list[list[str]]]:
    request = Request(url, headers={"User-Agent": "GDP-per-capita exercise/1.0"})
    with urlopen(request, timeout=30) as response:
        html = response.read().decode("utf-8")

    parser = WikipediaTableParser()
    parser.feed(html)
    return parser.tables


def parse_number(value: str) -> int | None:
    match = re.search(r"\d[\d,\s]*(?:\.\d+)?", value or "")
    if not match:
        return None
    number = match.group(0).replace(",", "").replace(" ", "")
    return int(float(number))


def normalize_country(name: str) -> str:
    name = re.sub(r"\[[^\]]*\]", "", name).strip()
    aliases = {
        "Côte d'Ivoire": "Ivory Coast",
        "Czechia": "Czech Republic",
        "DR Congo": "Democratic Republic of the Congo",
        "Democratic Republic of the Congo": "Democratic Republic of the Congo",
        "Republic of the Congo": "Republic of the Congo",
        "Russia": "Russia",
        "Türkiye": "Turkey",
        "United States": "United States",
        "United Kingdom": "United Kingdom",
    }
    return aliases.get(name, name)


def find_table(tables: list[list[list[str]]], first_header: str) -> list[list[str]]:
    for table in tables:
        if table and table[0] and first_header.lower() in table[0][0].lower():
            return table
    raise ValueError(f"Could not find Wikipedia table starting with {first_header!r}")


def read_gdp(tables: list[list[list[str]]]) -> dict[str, int]:
    table = find_table(tables, "country")
    header = table[0]
    gdp_index = 1
    for index, title in enumerate(header):
        if "imf" in title.lower():
            gdp_index = index
            break

    result: dict[str, int] = {}
    for row in table[1:]:
        if len(row) <= gdp_index:
            continue
        country = normalize_country(row[0])
        gdp = parse_number(row[gdp_index])
        if country and gdp is not None:
            result[country] = gdp
    return result


def read_population(tables: list[list[list[str]]]) -> dict[str, int]:
    table = find_table(tables, "location")
    result: dict[str, int] = {}
    for row in table[1:]:
        if len(row) < 2:
            continue
        country = normalize_country(row[0])
        population = parse_number(row[1])
        if country and population is not None:
            result[country] = population
    return result


def build_summary(
    gdp: dict[str, int],
    population: dict[str, int],
) -> list[dict[str, int | float | str]]:
    result: list[dict[str, int | float | str]] = []
    for country, gdp_value in gdp.items():
        population_value = population.get(country)
        if population_value:
            per_capita = gdp_value * 1_000_000 / population_value
            result.append(
                {
                    "country": country,
                    "gdp": gdp_value,
                    "population": population_value,
                    "percapita": round(per_capita, 2),
                }
            )
    return sorted(result, key=lambda row: str(row["country"]).lower())


def write_csv(
    rows: list[dict[str, int | float | str]],
    output_file: str | Path = OUTPUT_FILE,
) -> None:
    path = Path(output_file)
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["country", "gdp", "population", "percapita"],
        )
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    gdp = read_gdp(fetch_tables(GDP_URL))
    population = read_population(fetch_tables(POPULATION_URL))
    write_csv(build_summary(gdp, population))


if __name__ == "__main__":
    main()
