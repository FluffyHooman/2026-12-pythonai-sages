from __future__ import annotations

import sqlite3
from pathlib import Path
from urllib.request import urlretrieve

import pandas as pd

DB_URL: str = "https://python3.info/_static/shop.db"
DB_PATH: Path = Path(__file__).with_name("shop.db")


def ensure_database(db_path: Path, url: str = DB_URL) -> None:
    """Ensure that the SQLite database file exists locally."""
    if db_path.exists():
        return

    db_path.parent.mkdir(parents=True, exist_ok=True)
    urlretrieve(url, db_path)


def load_table(conn: sqlite3.Connection, table_name: str) -> pd.DataFrame:
    """Load a whole SQL table into a DataFrame."""
    return pd.read_sql_query(f"SELECT * FROM {table_name}", conn)


def solve(db_path: Path = DB_PATH) -> list[str]:
    """Compute answers for all assignment questions using pandas."""
    ensure_database(db_path)

    with sqlite3.connect(db_path) as conn:
        users = load_table(conn, "users")
        products = load_table(conn, "products")
        orders = load_table(conn, "orders")
        addresses = load_table(conn, "addresses")

    orders_with_users = orders.merge(users, left_on="user_id", right_on="id", suffixes=("", "_user"))
    orders_with_products = orders_with_users.merge(products, left_on="product_id", right_on="id", suffixes=("", "_product"))

    shipment_addresses = addresses[addresses["type"] == "shipment"][["user_id", "country"]]
    orders_with_country = orders_with_products.merge(shipment_addresses, on="user_id", how="inner")

    women_total = float(orders_with_products.loc[orders_with_products["gender"] == "female", "price"].sum())

    product_counts = (
        orders_with_products.groupby("name", as_index=False)
        .size()
        .rename(columns={"name": "product_name", "size": "count"})
        .sort_values(["count", "product_name"], ascending=[False, True])
    )
    top_product = product_counts.iloc[0]

    country_orders = (
        orders_with_country.groupby("country", as_index=False)
        .agg(orders_count=("id", "size"), total=("price", "sum"))
        .sort_values(["orders_count", "total", "country"], ascending=[False, False, True])
    )
    top_country_by_orders = country_orders.iloc[0]

    country_totals = (
        orders_with_country.groupby("country", as_index=False)
        .agg(total=("price", "sum"))
        .sort_values(["total", "country"], ascending=[False, True])
    )
    top_country_by_total = country_totals.iloc[0]

    spenders = (
        orders_with_products.groupby(["user_id", "firstname", "lastname"], as_index=False)
        .agg(total=("price", "sum"))
        .sort_values(["total", "lastname", "firstname"], ascending=[False, True, True])
    )
    top_spender = spenders.iloc[0]

    order_leaders = (
        orders_with_users.groupby(["user_id", "firstname", "lastname"], as_index=False)
        .agg(orders_count=("id", "size"))
        .sort_values(["orders_count", "lastname", "firstname"], ascending=[False, True, True])
    )
    top_order_leader = order_leaders.iloc[0]

    return [
        f"1. Wszystkie kobiety złożyły zamówienia na łączną kwotę: {women_total:.2f}",
        f"2. Najczęściej kupowany produkt: {top_product['product_name']} ({int(top_product['count'])} razy)",
        (
            "3. Najwięcej zamówień ma kraj: "
            f"{top_country_by_orders['country']} ({int(top_country_by_orders['orders_count'])} zamówień), "
            f"łączna kwota: {float(top_country_by_orders['total']):.2f}"
        ),
        (
            "4. Najwyższą łączną kwotę zamówień ma kraj: "
            f"{top_country_by_total['country']} ({float(top_country_by_total['total']):.2f})"
        ),
        (
            "5. Najwięcej zapłaciła osoba: "
            f"{top_spender['firstname']} {top_spender['lastname']} ({float(top_spender['total']):.2f})"
        ),
        (
            "6. Najwięcej zamówień złożyła osoba: "
            f"{top_order_leader['firstname']} {top_order_leader['lastname']} "
            f"({int(top_order_leader['orders_count'])} zamówień)"
        ),
    ]


def main() -> None:
    for line in solve():
        print(line)


if __name__ == "__main__":
    main()

