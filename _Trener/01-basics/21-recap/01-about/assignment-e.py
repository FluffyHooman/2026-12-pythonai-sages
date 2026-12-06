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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> from pprint import pprint

>>> result = asgroups(DATA)
>>> pprint(result)
{'alice': ['users', 'staff'],
 'bin': ['bin'],
 'bob': ['users', 'staff'],
 'carol': ['users'],
 'daemon': ['daemon', 'bin'],
 'dave': ['users'],
 'eve': ['users', 'staff', 'admins'],
 'root': ['root', 'daemon', 'bin', 'sys']}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[tuple[str, str, str, str]]
type result = list[str]
asgroups: Callable[[data], result]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `asgroups()` która przekształci dane:
#    - parametr: `records: list[tuple[str,...]`
#    - zwraca: `dict[str,list[str]]`
# 2. Funkcja zwraca słownik z danymi dla każdego użytkownika:
#    - kluczem w słowniku jest `login` użytkownika
#    - wartością w słowniku jest lista grup, do których należy użytkownik
#    - przykład: {'alice': [...], 'bob': [...], 'carol': [...]}
#    - pomiń grupę bez użytkowników (pustą listę)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `len()`
# - `list[...]`
# - `... in tuple`
# - `str.splitlines()`
# - `str.isspace()`
# - `str.startswith()`
# - `str.split()`
# - `dict.get(...)`
# endregion

# Dane wejściowe
DATA = [
    # File: /etc/group
    ('root', '', '0', 'root'),
    ('daemon', '', '1', 'root,daemon'),
    ('bin', '', '2', 'root,bin,daemon'),
    ('sys', '', '3', 'root'),
    ('sudo', '', '4', ''),
    ('users', '', '1001', 'alice,bob,carol,dave,eve'),
    ('staff', '', '1002', 'alice,bob,eve'),
    ('admins', '', '1003', 'eve'),
]

# Oczekiwany wynik
# >>> asgroups(DATA)
# {'alice': ['users', 'staff'],
#  'bin': ['bin'],
#  'bob': ['users', 'staff'],
#  'carol': ['users'],
#  'daemon': ['daemon', 'bin'],
#  'dave': ['users'],
#  'eve': ['users', 'staff', 'admins'],
#  'root': ['root', 'daemon', 'bin', 'sys']}

# Twoje rozwiązanie
def asgroups(records, delimiter=','):
    """
    Structure of `/etc/group` file:

    | Field    | Type | Description                                   |
    |----------|------|-----------------------------------------------|
    | name     | str  | group name                                    |
    | password | str  | 'x' indicates that shadow passwords are used  |
    | gid      | int  | group id                                      |
    | members  | list | comma-separated logins matching `/etc/passwd` |

    Example:
    - users::1001:alice,bob,carol,dave,eve
    - [name]:[password]:[gid]:[members]
    """
    return ...

# Run Doctests
run_doctests(verbose=True)