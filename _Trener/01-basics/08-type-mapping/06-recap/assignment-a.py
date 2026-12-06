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

>>> pprint(result)
'Whisky'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
from unittest.mock import Mock

# Treść zadania
# 1. Użyj `DATA: dict` - alfabet fonetyczny pilotów
# 2. Poproś użytkownika o wprowadzenie litery
# 3. Zdefiniuj `result: str` z fonetyczną wymową litery
# 4. Jeżeli znak nie istnieje w alfabecie, przypisz: 'Missing'
# 5. Wymagania niefunkcjonalne:
#    - Użytkownik zawsze wpisze tylko jedną wielką literę lub cyfrę
#    - Nie używaj `if`, `try`, i `except`
#    - `Mock` zasymuluje wpisanie litery `W` przez użytkownika
#    - Skorzystaj z funkcji `input()` tak jak normalnie
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `input(prompt)`
# endregion

# Dane wejściowe
DATA = {
    'A': 'Alfa',
    'B': 'Bravo',
    'C': 'Charlie',
    'D': 'Delta',
    'E': 'Echo',
    'F': 'Foxtrot',
    'G': 'Golf',
    'H': 'Hotel',
    'I': 'India',
    'J': 'Juliet',
    'K': 'Kilo',
    'L': 'Lima',
    'M': 'Mike',
    'N': 'November',
    'O': 'Oscar',
    'P': 'Papa',
    'Q': 'Quebec',
    'R': 'Romeo',
    'S': 'Sierra',
    'T': 'Tango',
    'U': 'Uniform',
    'V': 'Victor',
    'W': 'Whisky',
    'X': 'X-Ray',
    'Z': 'Zulu',
}

input = Mock(side_effect=['W'])
letter = input('Type letter: ')

# Oczekiwany wynik
# >>> result
# 'Whisky'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)