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

>>> assert type(result) is set, \
'Variable `result` has an invalid type; expected: `set`.'

>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert None not in result, \
'None cannot be in `result` - it is not a group name'

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> assert len(result) == 3, \
'Variable `result` has an invalid length; expected: `3`.'

>>> 'users' in result
True
>>> 'staff' in result
True
>>> 'admins' in result
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: set[str]

# endregion

# Treść zadania
# 1. Użyj `DATA: list[tuple]`
# 2. Zdefiniuj `result: set` z unikalnymi nazwami grup z `DATA`
# 3. Pomiń, jeśli użytkownik nie ma grupy (tzn. grupa jest `None`)
# 4. Użyj składni rozpakowania w pętli for
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `a,b,c,d,e = (1,2,3,4,5)`
# - `set.add()`
# endregion

# Dane wejściowe
DATA = [
    ('firstname', 'lastname', 'group'),
    ('Alice', 'Apricot', 'users'),
    ('Bob', 'Blackthorn', 'users'),
    ('Carol', 'Corn', 'staff'),
    ('Dave', 'Durian', 'staff'),
    ('Eve', 'Elderberry', 'admins'),
    ('Mallory', 'Melon', None),
]

# Oczekiwany wynik
# >>> result
# {'users', 'staff', 'admins'}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)