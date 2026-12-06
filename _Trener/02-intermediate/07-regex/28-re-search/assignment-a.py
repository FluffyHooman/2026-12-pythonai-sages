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

# Referencje
# [1] Wikipedia: Apollo 11
#     URL: https://en.wikipedia.org/wiki/Apollo_11
#     Year: 2019
#     Retrieved: 2019-12-14

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is not type(None), \
'Variable `result1` has an invalid type; expected other than `None`.'

>>> assert type(result1) is tuple, \
'Variable `result1` has an invalid type; expected: `tuple`.'

>>> assert all(type(x) is int for x in result1), \
'Variable `result1` has elements of an invalid type; all items should be: `int`.'

>>> assert len(result1) == 2, \
'Variable `result1` has an invalid length; expected: `2`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is not type(None), \
'Variable `result2` has an invalid type; expected other than `None`.'

>>> assert type(result2) is tuple, \
'Variable `result2` has an invalid type; expected: `tuple`.'

>>> assert all(type(x) is int for x in result2), \
'Variable `result2` has elements of an invalid type; all items should be: `int`.'

>>> assert len(result2) == 2, \
'Variable `result2` has an invalid length; expected: `2`.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is not type(None), \
'Variable `result3` has an invalid type; expected other than `None`.'

>>> assert type(result3) is tuple, \
'Variable `result3` has an invalid type; expected: `tuple`.'

>>> assert all(type(x) is int for x in result3), \
'Variable `result3` has elements of an invalid type; all items should be: `int`.'

>>> assert len(result3) == 2, \
'Variable `result3` has an invalid length; expected: `2`.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is type(None), \
'Variable `result4` has an invalid type; expected: `None`.'

>>> print(result1)
(78, 92)
>>> print(result2)
(116, 127)
>>> print(result3)
(562, 577)
>>> print(result4)
None
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: tuple[int,int] | None
result2: tuple[int,int] | None
result3: tuple[int,int] | None
result4: tuple[int,int] | None

# endregion

# Importy
import re

# Treść zadania
# 1. Zdefiniuj zmienne z pozycją startu i końca w `DATA`:
#    - `result1: tuple[int,int]` dla 'Neil Armstrong'
#    - `result2: tuple[int,int]` dla 'Buzz Aldrin'
#    - `result3: tuple[int,int]` dla 'Michael Collins'
#    - `result4: tuple[int,int]` dla 'Alice Apricot'
# 2. Dla każdego ciągu znaków zwracaj tuple np. `(10, 20)`
# 3. Jeżeli ciąg znaków nie jest obecny w `DATA` przypisz `None`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `re.search()`
# - `re.Match.span()`
# endregion

# Dane wejściowe
DATA = (
    "Apollo 11 was the spaceflight that first landed humans on the Moon. "
    "Commander Neil Armstrong and lunar module pilot Buzz Aldrin formed "
    "the American crew that landed the Apollo Lunar Module Eagle on "
    "July 20, 1969, at 20:17 UTC. Armstrong became the first person to "
    "step onto the lunar surface six hours and 39 minutes later on "
    "July 21 at 02:56 UTC; Aldrin joined him 19 minutes later. They spent "
    "about two and a quarter hours together outside the spacecraft, "
    "and they collected 47.5 pounds (21.5 kg) of lunar material to bring "
    "back to Earth. Command module pilot Michael Collins flew the command "
    "module Columbia alone in lunar orbit while they were on the Moon's "
    "surface. Armstrong and Aldrin spent 21 hours, 36 minutes on the "
    "lunar surface at a site they named Tranquility Base before lifting "
    "off to rejoin Columbia in lunar orbit. "
)

# Oczekiwany wynik
# >>> print(result1)
# (78, 92)
#
# >>> print(result2)
# (116, 127)
#
# >>> print(result3)
# (562, 577)
#
# >>> print(result4)
# None

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...

# Run Doctests
run_doctests(verbose=True)