with sqlite3.connect(FILE) as db:
    data.to_sql('users', db, if_exists='replace')