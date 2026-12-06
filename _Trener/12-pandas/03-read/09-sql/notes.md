---
url: https://python3.info/pandas/read/sql.html
---

# Read SQL
* `pd.read_sql()`
* Read SQL query or database table into a DataFrame.
* This function is a convenience wrapper around `read_sql_table` and `read_sql_query` (for backward compatibility)
* A SQL query will be routed to `read_sql_query`
* While a database table name will be routed to `read_sql_table`.

```pycon



```

## Download Database

```pycon



```

## SQLAlchemy
* Create a SQLAlchemy engine to connect to the database
* `from sqlalchemy import create_engine`
* `engine = create_engine('sqlite:////tmp/myfile.db')`
* `with engine.connect() as db: ...`

```pycon



```

## Read SQL Table
* `pd.read_sql_table()`
* Read SQL database table into a DataFrame
* Works only with SQLAlchemy, not with sqlite3

```pycon



```

## Read SQL Query
* `pd.read_sql_query()`
* Read SQL query into a DataFrame

```pycon



```

