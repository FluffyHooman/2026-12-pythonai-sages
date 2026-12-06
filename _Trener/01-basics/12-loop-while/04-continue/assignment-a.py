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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> from pprint import pprint
>>> pprint(result)
['We choose to go to the Moon.',
 'We choose to go to the Moon in this decade and do the other things.',
 'Not because they are easy, but because they are hard.',
 'Because that goal will serve to organize and measure the best of our '
 'energies a skills.',
 'Because that challenge is one that we are willing to accept.',
 'One we are unwilling to postpone.',
 'And one we intend to win']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: list[str]`
# 2. Użyj `while` do iteracji po `DATA`
# 3. Jeżeli linia jest pusta, to ją pomiń
# 4. Jeżeli linia ma tylko spacje, to ją pomiń
# 5. Jeżeli zaczyna się od znaku komentarza `#`, to ją pomiń
# 6. W przeciwnym wypadku dodaj linię do `result`
# 7. Use `continue` keyword
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Stop` or `Ctrl+C` kills infinite loop
# - `len(object)` - length of an object
# - `<` - less than operator
# - `+=` - increment add operator
# - `==` - equals operator
# - `list[index]`
# - `list.isspace()`
# - `list.startswith(str)`
# - `list.append(obj)` - add obj at the end of a list
# endregion

# Dane wejściowe
DATA = ['',
    '# "Moon Speech" by John F. Kennedy',
    '# Rice Stadium, Houston, TX, 1962-09-12',
    '# Source: http://er.jsc.nasa.gov/seh/ricetalk.htm',
    ' ',
    'We choose to go to the Moon.',
    'We choose to go to the Moon in this decade and do the other things.',
    'Not because they are easy, but because they are hard.',
    'Because that goal will serve to organize and measure the best of our energies a skills.',
    'Because that challenge is one that we are willing to accept.',
    'One we are unwilling to postpone.',
    'And one we intend to win',
]

# Oczekiwany wynik
# >>> result
# ['We choose to go to the Moon.',
#  'We choose to go to the Moon in this decade and do the other things.',
#  'Not because they are easy, but because they are hard.',
#  'Because that goal will serve to organize and measure the best of our '
#  'energies a skills.',
#  'Because that challenge is one that we are willing to accept.',
#  'One we are unwilling to postpone.',
#  'And one we intend to win']

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)