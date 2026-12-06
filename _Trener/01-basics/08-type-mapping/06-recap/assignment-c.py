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

>>> from pprint import pprint
>>> import string

>>> assert letter is not Ellipsis, \
'Variable `letter` has an invalid value; assign result of your program to it.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert result not in PL.keys(), \
'Result should not be in PL dict'

>>> assert result in string.ascii_letters, \
'Result should be an ASCII letter'

>>> pprint(result)
'o'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
from unittest.mock import Mock

# Treść zadania
# 1. Użyj `PL: dict` z polskimi znakami diakrytycznymi
# 2. Poproś użytkownika o wprowadzenie pojedynczej litery
# 3. Zamień literę na małą
# 4. Jeżeli litera jest w `PL` to użyj wartości konwersji dla litery
# 5. Wymagania niefunkcjonalne:
#    - Użytkownik zawsze wpisze tylko jedną wielką literę
#    - Użytkownik nie wpisze żadnych nieprawidłowych znaków lub cyfr
#    - Nie używaj `if`, `try`, i `except`
#    - Skorzystaj z funkcji `input()` tak jak normalnie
#    - `Mock` zasymuluje wpisanie litery `O` przez użytkownika
#    - Zwróć uwagę, że litera `O` nie jest w `PL`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Przykład
# | Input | Output |
# |-------|--------|
# |   a   |    a   |
# |   A   |    a   |
# |   ą   |    a   |
# |   Ą   |    a   |
# |   b   |    b   |
# |   B   |    B   |
# |   c   |    c   |
# |   C   |    c   |
# |   ć   |    c   |
# |   Ć   |    c   |
# |  ...  |   ...  |

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `input()`
# - `str.lower()`
# endregion

# Dane wejściowe
PL = {
    'ą': 'a',
    'ć': 'c',
    'ę': 'e',
    'ł': 'l',
    'ń': 'n',
    'ó': 'o',
    'ś': 's',
    'ż': 'z',
    'ź': 'z',
}

input = Mock(side_effect=['O'])
letter = input('Type letter: ').lower()

# Oczekiwany wynik
# >>> result
# 'o'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)