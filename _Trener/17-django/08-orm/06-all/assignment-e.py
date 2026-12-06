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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> from django.db.models.query import QuerySet
>>> assert type(result) is QuerySet, \
'Variable `result` has an invalid type; expected: `QuerySet`.'

>>> from pprint import pprint
>>> pprint(result)
<QuerySet [{'firstname': 'Mark', 'lastname': 'Watney'}, {'firstname': 'Melissa', 'lastname': 'Lewis'}, {'firstname': 'Rick', 'lastname': 'Martinez'}, {'firstname': 'Alex', 'lastname': 'Vogel'}, {'firstname': 'Beth', 'lastname': 'Johanssen'}, {'firstname': 'Chris', 'lastname': 'Beck'}]>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: QuerySet

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from django.db.models import QuerySet
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zdefiniuj zmienną `result` z wynikiem zapytania:
#    Wybierz `firstname` i `lastname` wszystkich klientów
# 2. Wynik powinien być jako `QuerySet` od `list[dict]`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `.values()`
# endregion

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)