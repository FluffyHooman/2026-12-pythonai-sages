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

>>> from django.db.models import QuerySet
>>> assert type(result) is QuerySet, \
'Variable `result` has an invalid type; expected: `int`.'

>>> from pprint import pprint
>>> pprint(result)
<QuerySet [{'fullname': 'Mark Watney'}, {'fullname': 'Melissa Lewis'}, {'fullname': 'Rick Martinez'}, {'fullname': 'Alex Vogel'}, {'fullname': 'Beth Johanssen'}, {'fullname': 'Chris Beck'}]>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: int

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from django.db.models import F, Value
from django.db.models.functions import Concat
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Użyj queryset `DATA` zawierający wszystkich Klientów
# 2. Zmodyfikuj queryset aby dodać pole `fullname` przez połączenie pola `firstname`, spacji i `lastname`
# 3. Wynik przedstaw jako `list[dic]` (`.values('fullname')`)
# 4. Użyj `F`, `Concat` i `Value`

# Przykład
# >>> result
# <QuerySet [{'fullname': 'Mark Watney'}, {'fullname': 'Melissa Lewis'}, {'fullname': 'Rick Martinez'}, {'fullname': 'Alex Vogel'}, {'fullname': 'Beth Johanssen'}, {'fullname': 'Chris Beck'}]>

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `F()`
# - `Concat()`
# - `Value()`
# endregion

# Dane wejściowe
DATA = Customer.objects.all()

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)