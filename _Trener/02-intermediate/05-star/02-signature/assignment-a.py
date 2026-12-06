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

>>> from inspect import isfunction
>>> assert isfunction(take_damage)

>>> take_damage(1)

>>> take_damage(1, 2)
Traceback (most recent call last):
TypeError: take_damage() takes 1 positional argument but 2 were given

>>> take_damage()
Traceback (most recent call last):
TypeError: take_damage() missing 1 required positional argument: 'dmg'

>>> take_damage(dmg=1)  # doctest: +NORMALIZE_WHITESPACE
Traceback (most recent call last):
TypeError: take_damage() got some positional-only arguments passed as
keyword arguments: 'dmg'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
take_damage: Callable[[int], None]

# endregion

# Treść zadania
# 1. Zrefaktoruj funkcję `take_damage`
# 2. Funkcja przyjmuje jeden argument `dmg` i zawsze zwraca `None`
# 3. Argument można podawać tylko pozycyjnie
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> take_damage(1)
#
# >>> take_damage(1, 2)
# Traceback (most recent call last):
# TypeError: take_damage() takes 1 positional argument but 2 were given
#
# >>> take_damage()
# Traceback (most recent call last):
# TypeError: take_damage() missing 1 required positional argument: 'dmg'
#
# >>> take_damage(dmg=1)  # doctest: +NORMALIZE_WHITESPACE
# Traceback (most recent call last):
# TypeError: take_damage() got some positional-only arguments passed as
# keyword arguments: 'dmg'

# Twoje rozwiązanie
def take_damage(dmg):
    return None

# Run Doctests
run_doctests(verbose=True)