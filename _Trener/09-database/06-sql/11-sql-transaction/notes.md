---
url: https://python3.info/database/sql/sql-transaction.html
---

# SQL Transaction
* Any command that accesses the database will automatically start a transaction
* Automatically started transactions are committed when the last SQL statement finishes
* Transactions can be started manually using the BEGIN command.
* Transactions usually persist until the next COMMIT or ROLLBACK command.
* ACID - four standard properties
* Atomicity
* Consistency
* Isolation
* Durability

```pycon



```

## ACID

```pycon



```

## Begin
* Starts a transaction
* `BEGIN` or `BEGIN TRANSACTION`

```pycon



```

## Rollback
* Perform a revert of all operations

```pycon



```

## Commit
* Executes all operations
* `COMMIT` or `END TRANSACTION`

```pycon



```

