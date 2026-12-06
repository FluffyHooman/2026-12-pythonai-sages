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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert type(result['products_name']) is str, \
'Variable `result["products_name"]` has invalid type, should be str'

>>> assert type(result['orders']) is int, \
'Variable `result["orders"]` has invalid type, should be int'

>>> from pprint import pprint
>>> pprint(result, sort_dicts=True)
{'orders': 6, 'products_name': 'Romeo'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|int]

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from django.db.models import Count, F
from shop.models import Order

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Wyświetl dane odpowiadające na pytanie:
#    Liczbę zamówień i nazwę produktu,
#    który był najczęściej kupowany

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)