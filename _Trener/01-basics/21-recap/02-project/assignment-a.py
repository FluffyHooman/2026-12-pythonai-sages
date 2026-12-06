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

>>> assert isclass(Dragon), \
'Object `Dragon` has an invalid type; expected: `class`.'

>>> wawelski = Dragon('Wawelski', position_x=50, position_y=100)
>>> wawelski.set_position(x=10, y=20)
>>> wawelski.get_position()
(10, 20)
>>> wawelski.move(left=10, down=20)
>>> wawelski.move(left=10, right=15)
>>> wawelski.move(right=15, up=5)
>>> wawelski.move(down=5)
>>> wawelski.get_position()
(20, 40)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Dragon: type

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `Dragon`
# 2. Zdefiniuj metodę `__init__()` przyjmującą trzy argumenty:
#    `name`, `position_x` (domyślnie 0) i `position_y` (domyślnie 0)
#    i ustawia je jako pola
# 3. Zdefiniuj metodę `set_position()` która przyjmuje `x` i `y`
#    i ustawia `position_x` i `position_y`
# 4. Zdefiniuj metodę `get_position()` która zwraca
#    krotkę z `position_x` i `position_y`
# 5. Zdefiniuj metodę `move()` która przyjmuje cztery argumenty
#    `left`, `right`, `up`, `down`, wszystkie domyślnie 0
#    i zmienia `position_x` i `position_y` odpowiednio
# 6. Lewy górny róg to (0, 0):
#    - Poruszanie w prawo zwiększa `position_x`
#    - Poruszanie w lewo zmniejsza `position_x`
#    - Poruszanie w dół zwiększa `position_y`
#    - Poruszanie w górę zmniejsza `position_y`
#    - Zwróć uwagę, że w grafice komputerowej oś `y` jest odwrócona
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> wawelski = Dragon('Wawelski', position_x=50, position_y=100)
# >>> wawelski.set_position(x=10, y=20)
# >>> wawelski.get_position()
# (10, 20)
# >>> wawelski.move(left=10, down=20)
# >>> wawelski.move(left=10, right=15)
# >>> wawelski.move(right=15, up=5)
# >>> wawelski.move(down=5)
# >>> wawelski.get_position()
# (20, 40)

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)