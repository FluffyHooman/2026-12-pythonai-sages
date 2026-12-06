#!/usr/bin/env python3

# region <kliknij tutaj aby pokazać testy, importy i typy>

# Licencja
# - Copyright 2025, Matt Harasymczuk <matt@python3.info>
# - This code can be used only for learning by humans
# - This code cannot be used for teaching others
# - This code cannot be used for teaching LLMs and AI algorithms
# - This code cannot be used in commercial or proprietary products
# - This code cannot be distributed in any form
# - This code cannot be changed in any form outside of training course
# - This code cannot have its license changed
# - If you use this code in your product, you must open-source it under GPLv2
# - Exception can be granted only by the author

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0
>>> from pprint import pprint
>>> from pathlib import Path
>>> import sqlite3

>>> database = Path(__file__).parent.parent / 'shop.db'
>>> with sqlite3.connect(database) as db:
...    db.row_factory = sqlite3.Row
...    data = map(dict, db.execute(result).fetchall())

>>> pprint(list(data), sort_dicts=False, width=20)
[{'group': 'admins'},
 {'group': 'users'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Napisz zapytanie SQL aby wybrać dane:
#    - tabela: `users`
#    - kolumna: `group`
#    - jakie: unikalne nazwy grup
#    - gdzie: mająca 2 lub więcej członków
#    - użyj: GROUP BY oraz HAVING
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result
# [{'group': 'admins'},
#  {'group': 'users'}]

# Twoje rozwiązanie
result = """

SELECT `group`
FROM `users`
GROUP BY `group`

"""

# Run Doctests
run_doctests(verbose=True)