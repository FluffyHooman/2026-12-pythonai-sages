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

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from datetime import date
>>> age = date.today().year - 2000

>>> alice = User(
...     firstname='Alice',
...     lastname='Apricot',
...     birthdate=date(2000, 1, 1))

>>> assert hasattr(alice, 'age'), \
'Define property `age`'

>>> assert alice.age == age, \
f'Invalid age "{alice.age}", should be "{age}"'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
User: type
age: property

# endregion

# Importy
from datetime import date

# Treść zadania
# 1. Zdefiniuj property `age` w klasie `User`
# 2. Dostęp do `age` powinien zwrócić wiek użytkownika w pełnych latach
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `date.today()`
# - `timedelta.days`
# - `int()`
# endregion

# Dane wejściowe
YEAR = 365.25

# Oczekiwany wynik
# >>> alice = User(
# ...     firstname='Alice',
# ...     lastname='Apricot',
# ...     birthdate=date(2000, 1, 1))
#
# >>> alice.age
# 25

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname, birthdate):
        self.firstname = firstname
        self.lastname = lastname
        self.birthdate = birthdate

# Run Doctests
run_doctests(verbose=True)