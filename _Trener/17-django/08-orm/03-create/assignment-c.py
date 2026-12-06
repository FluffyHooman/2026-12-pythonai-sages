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
<Customer: John Doe>

>>> assert Customer.objects.filter(firstname='John', lastname='Doe').delete()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: Customer

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zdefiniuj zmienną `result` z wynikiem zapytania ORM dla
#    wyciągnięcia `Customer` lub stworzeniem nowego jak nie istnieje:
#    - firstname: John
#    - lastname: Doe
# 2. Stwórz instancję modelu i użyj metodę `.get_or_create()`
# 3. Zwróć uwagę, że metoda zwraca dwu elementową tuplę
#    a potrzebny jest tylko `Customer`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `.get_or_create()`
# endregion

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)