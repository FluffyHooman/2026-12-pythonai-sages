import sqlite3
from pathlib import Path
from urllib.request import urlopen


DATABASE_FILE = Path(__file__).with_name("shop.db")
DATABASE_URL = "https://python3.info/_static/shop.db"


def open_database() -> sqlite3.Connection:
    if not DATABASE_FILE.exists():
        with urlopen(DATABASE_URL, timeout=30) as response:
            DATABASE_FILE.write_bytes(response.read())

    connection = sqlite3.connect(DATABASE_FILE)
    connection.row_factory = sqlite3.Row
    return connection


def female_orders_total(connection: sqlite3.Connection) -> float:
    return connection.execute(
        """
        SELECT SUM(p.price)
        FROM orders AS o
        JOIN users AS u ON u.id = o.user_id
        JOIN products AS p ON p.id = o.product_id
        WHERE u.gender = 'female'
        """
    ).fetchone()[0] or 0.0


def most_purchased_product(connection: sqlite3.Connection) -> tuple[str, int]:
    row = connection.execute(
        """
        SELECT p.name, COUNT(*) AS purchases
        FROM orders AS o
        JOIN products AS p ON p.id = o.product_id
        GROUP BY p.id, p.name
        ORDER BY purchases DESC, p.name
        LIMIT 1
        """
    ).fetchone()
    return row["name"], row["purchases"]


def country_most_orders(connection: sqlite3.Connection) -> tuple[str, int, float]:
    row = connection.execute(
        """
        SELECT a.country, COUNT(*) AS orders, SUM(p.price) AS total
        FROM orders AS o
        JOIN addresses AS a
          ON a.user_id = o.user_id AND a.type = 'shipment'
        JOIN products AS p ON p.id = o.product_id
        GROUP BY a.country
        ORDER BY orders DESC, total DESC, a.country
        LIMIT 1
        """
    ).fetchone()
    return row["country"], row["orders"], row["total"]


def country_highest_total(connection: sqlite3.Connection) -> tuple[str, float]:
    row = connection.execute(
        """
        SELECT a.country, SUM(p.price) AS total
        FROM orders AS o
        JOIN addresses AS a
          ON a.user_id = o.user_id AND a.type = 'shipment'
        JOIN products AS p ON p.id = o.product_id
        GROUP BY a.country
        ORDER BY total DESC, a.country
        LIMIT 1
        """
    ).fetchone()
    return row["country"], row["total"]


def highest_spending_customer(
    connection: sqlite3.Connection,
) -> tuple[str, str, float]:
    row = connection.execute(
        """
        SELECT u.firstname, u.lastname, SUM(p.price) AS total
        FROM orders AS o
        JOIN users AS u ON u.id = o.user_id
        JOIN products AS p ON p.id = o.product_id
        GROUP BY u.id, u.firstname, u.lastname
        ORDER BY total DESC, u.lastname, u.firstname
        LIMIT 1
        """
    ).fetchone()
    return row["firstname"], row["lastname"], row["total"]


def most_orders_customer(connection: sqlite3.Connection) -> tuple[str, str, int]:
    row = connection.execute(
        """
        SELECT u.firstname, u.lastname, COUNT(*) AS orders
        FROM orders AS o
        JOIN users AS u ON u.id = o.user_id
        GROUP BY u.id, u.firstname, u.lastname
        ORDER BY orders DESC, u.lastname, u.firstname
        LIMIT 1
        """
    ).fetchone()
    return row["firstname"], row["lastname"], row["orders"]


def main() -> None:
    with open_database() as connection:
        female_total = female_orders_total(connection)
        product_name, product_count = most_purchased_product(connection)
        country, country_count, country_total = country_most_orders(connection)
        top_country, top_country_total = country_highest_total(connection)
        first_name, last_name, customer_total = highest_spending_customer(connection)
        frequent_name, frequent_last_name, customer_orders = most_orders_customer(
            connection
        )

    print(f"1. Kobiety zamówiły łącznie za {female_total:.2f}.")
    print(f"2. Najczęściej kupowany produkt: {product_name} ({product_count} razy).")
    print(
        f"3. Najwięcej zamówień: {country} "
        f"({country_count} zamówień, łącznie {country_total:.2f})."
    )
    print(
        f"4. Najwyższa łączna kwota: {top_country} "
        f"({top_country_total:.2f})."
    )
    print(
        f"5. Najwięcej zapłacił(a): {first_name} {last_name} "
        f"({customer_total:.2f})."
    )
    print(
        f"6. Najwięcej zamówień: {frequent_name} {frequent_last_name} "
        f"({customer_orders})."
    )


if __name__ == "__main__":
    main()