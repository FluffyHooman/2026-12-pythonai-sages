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

>>> from inspect import isclass, ismethod
>>> assert isclass(Point), \
'Object `Point` has an invalid type; expected: `class`.'

>>> assert isclass(Position), \
'Object `Position` has an invalid type; expected: `class`.'

>>> assert hasattr(Position, 'get_position'), \
'Object `Position` has an invalid attribute; expected: to have an attribute `get_position`.'

>>> assert hasattr(Position, 'set_position'), \
'Object `Position` has an invalid attribute; expected: to have an attribute `set_position`.'

>>> assert hasattr(Position, 'change_position'), \
'Object `Position` has an invalid attribute; expected: to have an attribute `change_position`.'

>>> assert ismethod(Position().get_position)
>>> assert ismethod(Position().set_position)
>>> assert ismethod(Position().change_position)

>>> class User(Position):
...     pass

>>> mark = User()

>>> mark.set_position(x=1, y=2)
>>> mark.get_position()
Point(x=1, y=2)

>>> mark.set_position(x=1, y=1)
>>> mark.change_position(right=1)
>>> mark.get_position()
Point(x=2, y=1)

>>> mark.set_position(x=1, y=1)
>>> mark.change_position(left=1)
>>> mark.get_position()
Point(x=0, y=1)

>>> mark.set_position(x=1, y=1)
>>> mark.change_position(down=1)
>>> mark.get_position()
Point(x=1, y=2)

>>> mark.set_position(x=1, y=1)
>>> mark.change_position(up=1)
>>> mark.get_position()
Point(x=1, y=0)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Point: type
Position: type
get_position: Callable[[object], object]
set_position: Callable[[object, int, int], None]
change_position: Callable[[object, int, int, int, int], None]

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Point`
# 2. Klasa `Point` ma atrybuty `x: int = 0` oraz `y: int = 0`
# 3. Zdefiniuj klasę `Position`
# 4. W `Position` zdefiniuj metodę `get_position(self) -> Point`
# 5. W `Position` zdefiniuj metodę `set_position(self, x: int, y: int) -> None`
# 6. W `Position` zdefiniuj metodę `change_position(self, left: int = 0, right: int = 0, up: int = 0, down: int = 0) -> None`
# 7. Przyjmij górny lewy róg ekranu za punkt początkowy:
#    - idąc w prawo dodajesz `x`
#    - idąc w lewo odejmujesz `x`
#    - idąc w górę odejmujesz `y`
#    - idąc w dół dodajesz `y`
# 8. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __repr__(self):
        return f'Point(x={self.x}, y={self.y})'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)