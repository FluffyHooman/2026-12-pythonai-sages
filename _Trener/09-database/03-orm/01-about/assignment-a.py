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
>>> assert isclass(Point), \
'Object `Point` has an invalid type; expected: `class`.'

>>> assert isclass(Path), \
'Object `Path` has an invalid type; expected: `class`.'

>>> pt = Point(1, 2)
>>> pt.x
1
>>> pt.y
2
>>> pt
Point(x=1, y=2)

>>> path = Path([
...     Point(x=1, y=2),
...     Point(x=3, y=4),
...     Point(x=5, y=6)]
... )

>>> path.points
[Point(x=1, y=2), Point(x=3, y=4), Point(x=5, y=6)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Point: type
Path: type

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Point` z:
#    - atrybut `x: int`
#    - atrybut `y: int`
#    - metodą `__repr__()` zwracającą f'Point(x={self.x}, y={self.y})'
# 2. Zdefiniuj klasę `Path` z atrybutami:
#    - `points: list[Point]` z domyślną pustą listą
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)