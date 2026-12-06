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

>>> result = aspasswd(DATA)
>>> pprint(result, sort_dicts=True)
{'alice': {'user_comment': 'Alice',
           'user_gid': 1000,
           'user_home': '/home/alice',
           'user_login': 'alice',
           'user_password': 'x',
           'user_shell': '/bin/bash',
           'user_uid': 1000},
 'bin': {'user_comment': 'bin',
         'user_gid': 2,
         'user_home': '/bin',
         'user_login': 'bin',
         'user_password': 'x',
         'user_shell': '/usr/sbin/nologin',
         'user_uid': 2},
 'bob': {'user_comment': 'Bob',
         'user_gid': 1001,
         'user_home': '/home/bob',
         'user_login': 'bob',
         'user_password': 'x',
         'user_shell': '/bin/bash',
         'user_uid': 1001},
 'carol': {'user_comment': 'Carol',
           'user_gid': 1002,
           'user_home': '/home/carol',
           'user_login': 'carol',
           'user_password': 'x',
           'user_shell': '/bin/bash',
           'user_uid': 1002},
 'daemon': {'user_comment': 'daemon',
            'user_gid': 1,
            'user_home': '/usr/sbin',
            'user_login': 'daemon',
            'user_password': 'x',
            'user_shell': '/usr/sbin/nologin',
            'user_uid': 1},
 'dave': {'user_comment': 'Dave',
          'user_gid': 1003,
          'user_home': '/home/dave',
          'user_login': 'dave',
          'user_password': 'x',
          'user_shell': '/bin/bash',
          'user_uid': 1003},
 'eve': {'user_comment': 'Eve',
         'user_gid': 1004,
         'user_home': '/home/eve',
         'user_login': 'eve',
         'user_password': 'x',
         'user_shell': '/bin/bash',
         'user_uid': 1004},
 'mallory': {'user_comment': 'Mallory',
             'user_gid': 1005,
             'user_home': '/home/mallory',
             'user_login': 'mallory',
             'user_password': 'x',
             'user_shell': '/bin/bash',
             'user_uid': 1005},
 'root': {'user_comment': 'root',
          'user_gid': 0,
          'user_home': '/root',
          'user_login': 'root',
          'user_password': 'x',
          'user_shell': '/bin/bash',
          'user_uid': 0},
 'sys': {'user_comment': 'sys',
         'user_gid': 3,
         'user_home': '/dev',
         'user_login': 'sys',
         'user_password': 'x',
         'user_shell': '/usr/sbin/nologin',
         'user_uid': 3}}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[tuple[str, str, str, str, str, str, str]]
type result = dict[str, dict[str, str|int]]
aspasswd: Callable[[data], result]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `aspasswd()` która przekształci dane:
#    - parametr: `records: list[tuple[str,...]`
#    - zwraca: `dict[str,dict]`
# 2. Funkcja zwraca słownik z danymi dla każdego użytkownika:
#    - kluczem w słowniku jest `login` użytkownika
#    - wartością w słowniku jest kolejny słownik z danymi
#    - przykład: {'alice': {...}, 'bob': {...}, 'carol': {...}}
#    - przekonwertuj `uid` i `gid` na liczby całkowite
# 3. Klucze słownika z danymi:
#    - `user_login: str` - nazwa użytkownika
#    - `user_password: str` - `x` znaczy, że hasło jest w pliku shadow
#    - `user_uid: int` - numer identyfikacyjny użytkownika
#    - `user_gid: int` - numer identyfikacyjny grupy
#    - `user_comment: str` - komentarz, np. imię i nazwisko
#    - `user_home: str` - ścieżka do katalogu domowego
#    - `user_shell: str` - ścieżka do programu uruchamianego po zalogowaniu
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `len()`
# - `int()`
# - `str.splitlines()`
# - `str.isspace()`
# - `str.startswith()`
# - `str.split()`
# endregion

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
# >>> aspasswd(DATA)
# 'alice': {'user_comment': 'Alice',
#            'user_gid': 1000,
#            'user_home': '/home/alice',
#            'user_login': 'alice',
#            'user_password': 'x',
#            'user_shell': '/bin/bash',
#            'user_uid': 1000},
#  'bob': {'user_comment': 'Bob',
#          'user_gid': 1001,
#          'user_home': '/home/bob',
#          'user_login': 'bob',
#          'user_password': 'x',
#          'user_shell': '/bin/bash',
#          'user_uid': 1001},
#  'carol': {'user_comment': 'Carol',
#            'user_gid': 1002,
#            'user_home': '/home/carol',
#            'user_login': 'carol',
#            'user_password': 'x',
#            'user_shell': '/bin/bash',
#            'user_uid': 1002},
# ...]

# Twoje rozwiązanie
def aspasswd(records):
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
    return {
        'user_login': ...,
        'user_password': ...,
        'user_uid': ...,
        'user_gid': ...,
        'user_comment': ...,
        'user_home': ...,
        'user_shell': ...
    }

# Run Doctests
run_doctests(verbose=True)