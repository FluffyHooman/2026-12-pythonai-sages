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

>>> assert type(result_mark) is dict
>>> assert type(result_nasa) is dict

>>> result_mark
{'name': 'Mark', 'country': 'USA', 'date': '1969-07-21'}

>>> result_nasa
{'name': 'Nasa', 'country': 'USA', 'date': '1969-07-21'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result_mark: dict[str,str]
result_nasa: dict[str,str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result_mark: dict[str,str]`
#    z wszystkimi atrybutami i wartościami obiektu `mark`
# 2. Zdefiniuj `result_nasa: dict[str,str]`
#    z wszystkimi atrybutami i wartościami obiektu `nasa`
# 3. Użyj `vars()`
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

mark = Astronaut('Mark', 'USA', '1969-07-21')
nasa = SpaceAgency('Nasa', 'USA', '1969-07-21')

# Oczekiwany wynik
# >>> result_mark
# {'name': 'Mark', 'country': 'USA', 'date': '1969-07-21'}
#
# >>> result_nasa
# {'name': 'Nasa', 'country': 'USA', 'date': '1969-07-21'}

# Twoje rozwiązanie
result_mark = ...
result_nasa = ...

# Run Doctests
run_doctests(verbose=True)