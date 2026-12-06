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
# [1] Monty Python
#     The Spanish Inquisition
#     Year: 1970
#     Retrieved: 2025-02-27
#     URL :https://people.csail.mit.edu/paulfitz/spanish/script.html

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from pprint import pprint

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> result.count('\\n')
4

>>> pprint(result)
('Nobody expects the Spanish Inquisition!\\n'
 'Our chief weapon is surprise.\\n'
 'Surprise and fear.\\n'
 'Fear and surprise.\\n')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Złącz linie z `DATA` za pomocą znaku końca linii `\n`
# 2. Zdefiniuj `result: str`z wynikiem
# 3. Użyj pętli `for` do iterowania po `DATA`
# 4. Nie używaj `str.join()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - POSIX defines a line as a string with a newline at the end
# - `str += str` - increment add operator
# endregion

# Dane wejściowe
DATA = [
    'Nobody expects the Spanish Inquisition!',
    'Our chief weapon is surprise.',
    'Surprise and fear.',
    'Fear and surprise.'
]

# Oczekiwany wynik
# >>> result
# ('Nobody expects the Spanish Inquisition!\n'
#  'Our chief weapon is surprise.\n'
#  'Surprise and fear.\n'
#  'Fear and surprise.\n')

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)