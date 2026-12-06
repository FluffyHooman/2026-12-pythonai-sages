from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any
from urllib.request import urlretrieve

DB_URL: str = "https://python3.info/_static/shop.db"
DB_PATH: Path = Path(__file__).with_name("shop.db")


def ensure_database(db_path: Path, url: str = DB_URL) -> None:
    """Ensure that the SQLite database file exists locally.

    If the file is missing, it is downloaded from `url`.

    Args:
        db_path: Local path to the SQLite database file.
        url: Source URL of the database.

    Raises:
        OSError: If the destination file cannot be written.
        URLError: If downloading the file fails.

    Examples:
        >>> from pathlib import Path
        >>> tmp = Path('shop.db')
        >>> isinstance(tmp, Path)
        True
    """
    if db_path.exists():
        return

    db_path.parent.mkdir(parents=True, exist_ok=True)
    urlretrieve(url, db_path)


def fetch_one(
    conn: sqlite3.Connection,
    query: str,
    params: tuple[Any, ...] = (),
) -> tuple[Any, ...]:
    """Execute a SQL query and return the first row.

    Args:
        conn: Open SQLite connection.
        query: SQL query text.
        params: Positional SQL parameters.

    Returns:
        The first returned row as a tuple.

    Raises:
        RuntimeError: If the query returns no rows.
    """
    row = conn.execute(query, params).fetchone()
    if row is None:
        raise RuntimeError("Query returned no rows")
    return row


def solve(db_path: Path = DB_PATH) -> list[str]:
    """Compute answers for all assignment questions.

    Args:
        db_path: Path to the SQLite database.

    Returns:
        Ordered list of six answer lines in Polish.

    Raises:
        sqlite3.DatabaseError: If SQL execution fails.
    """
    ensure_database(db_path)

    with sqlite3.connect(db_path) as conn:
        women_total, = fetch_one(
            conn,
            """
            SELECT ROUND(COALESCE(SUM(p.price), 0), 2)
            FROM orders o
            JOIN users u ON u.id = o.user_id
            JOIN products p ON p.id = o.product_id
            WHERE u.gender = 'female'
            """,
        )

        product_name, product_count = fetch_one(
            conn,
            """
            SELECT p.name, COUNT(*) AS cnt
            FROM orders o
            JOIN products p ON p.id = o.product_id
            GROUP BY p.id, p.name
            ORDER BY cnt DESC, p.name ASC
            LIMIT 1
            """,
        )

        country_most_orders, orders_count, orders_total = fetch_one(
            conn,
            """
            SELECT a.country, COUNT(*) AS cnt, ROUND(SUM(p.price), 2) AS total
            FROM orders o
            JOIN users u ON u.id = o.user_id
            JOIN addresses a ON a.user_id = u.id AND a.type = 'shipment'
            JOIN products p ON p.id = o.product_id
            GROUP BY a.country
            ORDER BY cnt DESC, total DESC, a.country ASC
            LIMIT 1
            """,
        )

        country_highest_total, highest_total = fetch_one(
            conn,
            """
            SELECT a.country, ROUND(SUM(p.price), 2) AS total
            FROM orders o
            JOIN users u ON u.id = o.user_id
            JOIN addresses a ON a.user_id = u.id AND a.type = 'shipment'
            JOIN products p ON p.id = o.product_id
            GROUP BY a.country
            ORDER BY total DESC, a.country ASC
            LIMIT 1
            """,
        )

        top_spender_firstname, top_spender_lastname, top_spender_total = fetch_one(
            conn,
            """
            SELECT u.firstname, u.lastname, ROUND(SUM(p.price), 2) AS total
            FROM orders o
            JOIN users u ON u.id = o.user_id
            JOIN products p ON p.id = o.product_id
            GROUP BY u.id, u.firstname, u.lastname
            ORDER BY total DESC, u.lastname ASC, u.firstname ASC
            LIMIT 1
            """,
        )

        top_orders_firstname, top_orders_lastname, top_orders_count = fetch_one(
            conn,
            """
            SELECT u.firstname, u.lastname, COUNT(*) AS cnt
            FROM orders o
            JOIN users u ON u.id = o.user_id
            GROUP BY u.id, u.firstname, u.lastname
            ORDER BY cnt DESC, u.lastname ASC, u.firstname ASC
            LIMIT 1
            """,
        )

    return [
        f"1. Wszystkie kobiety złożyły zamówienia na łączną kwotę: {women_total:.2f}",
        f"2. Najczęściej kupowany produkt: {product_name} ({product_count} razy)",
        f"3. Najwięcej zamówień ma kraj: {country_most_orders} ({orders_count} zamówień), łączna kwota: {orders_total:.2f}",
        f"4. Najwyższą łączną kwotę zamówień ma kraj: {country_highest_total} ({highest_total:.2f})",
        f"5. Najwięcej zapłaciła osoba: {top_spender_firstname} {top_spender_lastname} ({top_spender_total:.2f})",
        f"6. Najwięcej zamówień złożyła osoba: {top_orders_firstname} {top_orders_lastname} ({top_orders_count} zamówień)",
    ]


def main() -> None:
    """Run the assignment solution and print all answers."""
    for line in solve():
        print(line)


if __name__ == "__main__":
    main()

