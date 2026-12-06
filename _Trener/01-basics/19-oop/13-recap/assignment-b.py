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

>>> from inspect import isclass

>>> assert isclass(Astronaut), \
'Object `Astronaut` has an invalid type; expected: `class`.'

>>> assert isclass(SpaceAgency), \
'Object `SpaceAgency` has an invalid type; expected: `class`.'

>>> isinstance(mark, Astronaut)
True

>>> isinstance(nasa, SpaceAgency)
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
mark: object
nasa: object

# endregion

# Treść zadania
# 1. Stwórz instancję `mark` klasy `Astronaut`
# 2. Stwórz instancję `nasa` klasy `SpaceAgency`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Astronaut:
    pass

class SpaceAgency:
    pass

# Oczekiwany wynik
# >>> isinstance(mark, Astronaut)
# True
#
# >>> isinstance(nasa, SpaceAgency)
# True

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)