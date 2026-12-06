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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> from pprint import pprint
>>> result = asaccounts(DATA)

>>> pprint(result)
[('root', 0),
 ('daemon', 1),
 ('bin', 2),
 ('sys', 3),
 ('alice', 1000),
 ('bob', 1001),
 ('carol', 1002),
 ('dave', 1003),
 ('eve', 1004),
 ('mallory', 1005)]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[tuple[str, str, str, str, str, str, str]]
type result = list[tuple[str, int]]
asaccounts: Callable[[data], result]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `asaccounts()` która zwróci `login` i `uid` każdego użytkownika:
#   - parametr: `records: list[tuple[str,...]]`
#   - zwraca: `list[tuple[str, int]]`
# 2. Funkcja musi:
#   - wyodrębnić `login` i `uid` (numer identyfikacyjny użytkownika)
#   - przekonwertować `uid` na liczbę całkowitą
#   - zwrócić krotkę z `login` i `uid` dla każdego użytkownika
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    # File: /etc/passwd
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
# >>> asaccounts(DATA)
# [('root', 0),
#  ('daemon', 1),
#  ('bin', 2),
#  ('sys', 3),
#  ('alice', 1000),
#  ('bob', 1001),
#  ('carol', 1002),
#  ('dave', 1003),
#  ('eve', 1004),
#  ('mallory', 1005)]

# Twoje rozwiązanie
def asaccounts(records):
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