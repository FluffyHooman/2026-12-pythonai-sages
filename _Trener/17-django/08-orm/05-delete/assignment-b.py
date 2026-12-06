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

>>> result
(2, {'shop.Customer': 2})

>>> assert not Customer.objects.filter(firstname='John', lastname='Doe').exists()
>>> assert not Customer.objects.filter(firstname='Jane', lastname='Doe').exists()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: tuple[int, dict[str,int]]

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zdefiniuj zmienną `result` z wynikiem zapytania ORM dla
#    skasowaniem wielu `Customer`ów:
#    - lastname: Doe
# 2. Użyj metody `.delete()`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `.filter()`
# - `.delete()`
# endregion

# Dane wejściowe
Customer.objects.create(firstname='John', lastname='Doe')
Customer.objects.create(firstname='Jane', lastname='Doe')

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)