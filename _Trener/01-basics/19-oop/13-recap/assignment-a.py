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

>>> isinstance(Astronaut, type)
True

>>> isinstance(SpaceAgency, type)
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Astronaut: type
SpaceAgency: type

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Astronaut`
# 2. Zdefiniuj klasę `SpaceAgency`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> isinstance(Astronaut, type)
# True
#
# >>> isinstance(SpaceAgency, type)
# True

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)