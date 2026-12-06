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

>>> data = list(data)
>>> pprint(data, sort_dicts=False, width=79)
[{'firstname': 'Chris', 'lastname': 'Beck'},
 {'firstname': 'Beth', 'lastname': 'Johanssen'},
 {'firstname': 'Melissa', 'lastname': 'Lewis'},
 {'firstname': 'Rick', 'lastname': 'Martinez'},
 {'firstname': 'Alex', 'lastname': 'Vogel'},
 {'firstname': 'Mark', 'lastname': 'Watney'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Napisz zapytanie SQL aby wybrać dane:
#    - tabela: `users`
#    - kolumny: `firstname`, `lastname`
#    - kolejność1: `lastname` rosnąco wartości puste na końcu
#    - kolejność2: `firstname` malejąco wartości puste na początku
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result
# [{'firstname': 'Chris', 'lastname': 'Beck'},
#  {'firstname': 'Beth', 'lastname': 'Johanssen'},
#  {'firstname': 'Melissa', 'lastname': 'Lewis'},
#  {'firstname': 'Rick', 'lastname': 'Martinez'},
#  {'firstname': 'Alex', 'lastname': 'Vogel'},
#  {'firstname': 'Mark', 'lastname': 'Watney'}]

# Twoje rozwiązanie
result = """

SELECT `firstname`, `lastname`
FROM `users`
ORDER BY
    `lastname` ASC,
    `firstname` DESC

"""

# Run Doctests
run_doctests(verbose=True)