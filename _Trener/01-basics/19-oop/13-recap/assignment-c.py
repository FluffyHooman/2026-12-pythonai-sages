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

>>> from inspect import ismethod, signature

>>> mark = Astronaut('Mark', 'USA', '1969-07-21')
>>> nasa = Astronaut('Nasa', 'USA', '1969-07-21')

>>> assert ismethod(mark.__init__)
>>> assert ismethod(nasa.__init__)

>>> signature(Astronaut.__init__)
<Signature (self, name, country, date)>
>>> signature(SpaceAgency.__init__)
<Signature (self, name, country, date)>

>>> signature(mark.__init__)
<Signature (name, country, date)>
>>> signature(nasa.__init__)
<Signature (name, country, date)>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Astronaut: type
SpaceAgency: type

# endregion

# Treść zadania
# 1. Zmodyfikuj kod poniżej
# 2. Zdefiniuj metodę `__init__()` aby ustawiała atrybuty:
#    `self.name`, `self.country`, `self.date`
# 3. Atrybuty muszą być ustawiane z argumentów podanych przy inicjalizacji
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Astronaut:
    pass

class SpaceAgency:
    pass

# Run Doctests
run_doctests(verbose=True)