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
# [1] passwd(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/passwd/passwd.5.en.html

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> aslogin(DATA, 0)
'root'

>>> aslogin(DATA, 1000)
'alice'

>>> aslogin(DATA, 1001)
'bob'

>>> aslogin(DATA, 1005)
'mallory'

>>> assert aslogin(DATA, 999) is None, \
'Return `None` if user does not exist'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
aslogin: Callable[[str, int], str|None]

# endregion

# Treść zadania
# 1. Przetwórz `DATA: list[tuple[str,...]]` (treść pliku `/etc/passwd`):
#   - wyodrębnij `login` i `uid` (identyfikator użytkownika)
#   - zwróć `login` dla danego `user_id`
# 2. Stwórz funkcję `aslogin()`:
#    - parametr: `data: list[tuple[str,...]]` - rekordy z pliku `/etc/passwd`
#    - parametr: `user_id: int` - identyfikator użytkownika
#    - zwraca: `username | None`
# 3. Zwróć `None` jeżeli użytkownik nie istnieje
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('root', 'x', '0', '0', 'root', '/root', '/bin/bash'),
    ('daemon', 'x', '1', '1', 'daemon', '/usr/sbin', '/usr/sbin/nologin'),
    ('bin', 'x', '2', '2', 'bin', '/bin', '/usr/sbin/nologin'),
    ('sys', 'x', '3', '3', 'sys', '/dev', '/usr/sbin/nologin'),
    ('alice', 'x', '1000', '1000', 'Alice', '/home/alice', '/bin/bash'),
    ('bob', 'x', '1001', '1001', 'Bob', '/home/bob', '/bin/bash'),
    ('carol', 'x', '1002', '1002', 'Carol', '/home/carol', '/bin/bash'),
    ('dave', 'x', '1003', '1003', 'Dave', '/home/dave', '/bin/bash'),
    ('eve', 'x', '1004', '1004', 'Eve', '/home/eve', '/bin/bash'),
    ('mallory', 'x', '1005', '1005', 'Mallory', '/home/mallory', '/bin/bash'),
]

# Oczekiwany wynik
# >>> aslogin(DATA, 0)
# 'root'
#
# >>> aslogin(DATA, 1000)
# 'alice'
#
# >>> aslogin(DATA, 999)
# None

# Twoje rozwiązanie
def aslogin(data, user_id):
    """
    Structure of `/etc/passwd` file:

    | Field    | Type | Description                       |
    |----------|------|-----------------------------------|
    | login    | str  | login name                        |
    | password | str  | optional encrypted password       |
    | uid      | int  | numerical user ID                 |
    | gid      | int  | numerical group ID                |
    | comment  | str  | user name or comment field        |
    | home     | str  | user home directory               |
    | shell    | str  | optional user command interpreter |

    If the password field is a lower-case 'x', then the encrypted
    password is actually stored in the `/etc/shadow` file instead

    Example:
    - alice:x:1000:1000:Alice:/home/alice:/bin/bash
    - [login]:[password]:[uid]:[gid]:[comment]:[home]:[shell]
    """
    return ...

# Run Doctests
run_doctests(verbose=True)