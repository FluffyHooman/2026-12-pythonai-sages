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

>>> assert isinstance(mark, Astronaut)
>>> assert isinstance(nasa, SpaceAgency)
>>> assert 'Mark' in vars(mark).values()
>>> assert 'USA' in vars(mark).values()
>>> assert '1969-07-21' in vars(mark).values()
>>> assert 'Nasa' in vars(nasa).values()
>>> assert 'USA' in vars(nasa).values()
>>> assert '1969-07-21' in vars(nasa).values()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
mark: object
nasa: object

# endregion

# Treść zadania
# 1. Zmodyfikuj kod poniżej
# 2. Ustaw atrybuty instancji `mark` aby zamodelować dane:
#    {'name': 'Mark', 'country': 'USA', 'date': '1969-07-21'}
# 3. Ustaw atrybuty instancji `nasa` aby zamodelować dane:
#    {'name': 'Nasa', 'country': 'USA', 'date': '1969-07-21'}
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Astronaut:
    def __init__(self, name, country, date):
        self.name = name
        self.country = country
        self.date = date

class SpaceAgency:
    def __init__(self, name, country, date):
        self.name = name
        self.country = country
        self.date = date

# Twoje rozwiązanie
mark = ...
nasa = ...

# Run Doctests
run_doctests(verbose=True)