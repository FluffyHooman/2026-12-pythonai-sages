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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is tuple, \
'Variable `result1` has an invalid type; expected: `tuple`.'

>>> assert len(result1) == 3, \
'Variable `result1` has an invalid length; expected: `3`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is tuple, \
'Variable `result2` has an invalid type; expected: `tuple`.'

>>> assert len(result2) == 3, \
'Variable `result2` has an invalid length; expected: `3`.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is tuple, \
'Variable `result3` has an invalid type; expected: `tuple`.'

>>> assert len(result3) == 3, \
'Variable `result3` has an invalid length; expected: `3`.'

>>> result1
('Bob', 'Blackthorn', 31)

>>> result2
('Dave', 'Durian', 33)

>>> result3
('Mallory', 'Melon', 15)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: tuple[str, str, str] | tuple[str,str,int]
result2: tuple[str, str, str] | tuple[str,str,int]
result3: tuple[str, str, str] | tuple[str,str,int]

# endregion

# Treść zadania
# 1. Zdefiniuj `result1: tuple` z wierszem z `DATA` o indeksie 2
# 2. Zdefiniuj `result2: tuple` z wierszem z `DATA` o indeksie 4
# 3. Zdefiniuj `result3: tuple` z wierszem z `DATA` o indeksie 6
# 4. Użyj getitem, tj. `list[index]`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

# Oczekiwany wynik
# >>> result1
# ('Bob', 'Blackthorn', 31)
#
# >>> result2
# ('Dave', 'Durian', 33)
#
# >>> result3
# ('Mallory', 'Melon', 15)

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)