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

>>> assert isfunction(can_login), \
'Create can_login() function'

>>> assert isfunction(can_login('field', 'value')), \
'can_login() should take two positional arguments'

>>> assert isfunction(can_login(field='field', value='value')), \
'can_login() should take two keyword arguments: field and value'

>>> assert isfunction(can_login('field', 'value')(lambda: ...)), \
'can_login() should return decorator which can take a function'

>>> group1 = [
...     {'is_staff': True, 'username': 'mwatney'},
...     {'is_staff': True, 'username': 'mlewis'},
...     {'is_staff': True, 'username': 'rmartinez'},
... ]
...
>>> group2 = [
...     {'is_staff': False, 'username': 'avogel'},
...     {'is_staff': True,  'username': 'bjohanssen'},
...     {'is_staff': True,  'username': 'cbeck'},
... ]

>>> @can_login(field='is_staff', value=True)
... def login(users):
...    users = ', '.join(user['username'] for user in users)
...    return f'Logging-in: {users}'

>>> login(group1)
'Logging-in: mwatney, mlewis, rmartinez'

>>> login(group2)
Traceback (most recent call last):
PermissionError: avogel is not a staff

>>> @can_login(field='is_staff', value='yes')
... def login(users):
...    users = ', '.join(user['username'] for user in users)
...    return f'Logging-in: {users}'

>>> login(group1)
Traceback (most recent call last):
PermissionError: mwatney is not a staff

>>> login(group2)
Traceback (most recent call last):
PermissionError: avogel is not a staff
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
can_login: Callable[[str,str], Callable]

# endregion

# Treść zadania
# 1. Stwórz dekorator `can_login`
# 2. Aby odpowiedzieć czy osoba jest staff sprawdź pole:
#    `is_staff` in `users: list[dict]`
# 3. Dekorator wywoła dekorowaną funkcję, tylko gdy każdy członek
#    grupy ma pole o podanej wartości
# 4. Nazwa pola i wartość są podawane jako argumenty nazwane do dekoratora
# 5. Jeżeli użytkownik nie jest staff:
#    podnieś `PermissionError` z komunikatem `USERNAME is not a staff`,
#    gdzie USERNAME to username użytkownika
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def can_login(field, value):
    def decorator(func):
        def wrapper(users):
            return func(users)
        return wrapper
    return decorator

# Run Doctests
run_doctests(verbose=True)