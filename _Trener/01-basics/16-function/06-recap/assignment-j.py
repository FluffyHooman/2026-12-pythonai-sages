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

>>> assert pilot_say is not Ellipsis, \
'Variable `pilot_say` has an invalid value; assign result of your program to it.'

>>> assert isfunction(pilot_say), \
'Object `pilot_say` must be a function'

>>> pilot_say(1)
'one'
>>> pilot_say(+1)
'one'
>>> pilot_say(-1)
'minus one'
>>> pilot_say(1+1)
'two'
>>> pilot_say(1-1)
'zero'
>>> pilot_say(1969)
'one niner six niner'
>>> pilot_say(31337)
'tree one tree tree seven'
>>> pilot_say(13.37)
'one tree and tree seven'
>>> pilot_say(31.337)
'tree one and tree tree seven'
>>> pilot_say(-1969)
'minus one niner six niner'
>>> pilot_say(-31.337)
'minus tree one and tree tree seven'
>>> pilot_say(-49.35)
'minus fower niner and tree fife'
>>> pilot_say(1.0)
'one and zero'
>>> pilot_say(1.)
'one and zero'
>>> pilot_say(123.)
'one two tree and zero'
>>> pilot_say(123.0)
'one two tree and zero'
>>> pilot_say(.44)
'zero and fower fower'
>>> pilot_say(1-)
Traceback (most recent call last):
SyntaxError: invalid syntax
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
pilot_say: Callable[[int|float], str]

# endregion

# Treść zadania
# 1. Dany jest alfabet pilotów dla numerów
# 2. Przekonwertuj `DATA: dict[int, str]` na `data: dict[str,str]`
#    (klucze jako `str`)
# 3. Zdefiniuj funkcję `pilot_say` konwertującą `int` lub `float`
#    na formę tekstową w mowie pilotów
# 4. Nie możesz zmieniać `DATA`, ale możesz modyfikować `data`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = {
    0: 'zero',
    1: 'one',
    2: 'two',
    3: 'tree',
    4: 'fower',
    5: 'fife',
    6: 'six',
    7: 'seven',
    8: 'ait',
    9: 'niner',
}

# Oczekiwany wynik
# >>> pilot_say(1)
# 'one'
#
# >>> pilot_say(+1)
# 'one'
#
# >>> pilot_say(-1)
# 'minus one'
#
# >>> pilot_say(1+1)
# 'two'
#
# >>> pilot_say(1-1)
# 'zero'
#
# >>> pilot_say(1969)
# 'one niner six niner'
#
# >>> pilot_say(31337)
# 'tree one tree tree seven'
#
# >>> pilot_say(13.37)
# 'one tree and tree seven'
#
# >>> pilot_say(31.337)
# 'tree one and tree tree seven'
#
# >>> pilot_say(-1969)
# 'minus one niner six niner'
#
# >>> pilot_say(-31.337)
# 'minus tree one and tree tree seven'
#
# >>> pilot_say(-49.35)
# 'minus fower niner and tree fife'
#
# >>> pilot_say(1.0)
# 'one and zero'
#
# >>> pilot_say(1.)
# 'one and zero'
#
# >>> pilot_say(123.)
# 'one two tree and zero'
#
# >>> pilot_say(123.0)
# 'one two tree and zero'
#
# >>> pilot_say(.44)
# 'zero and fower fower'
#
# >>> pilot_say(1-)
# Traceback (most recent call last):
# SyntaxError: invalid syntax

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)