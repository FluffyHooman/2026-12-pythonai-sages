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
# [1] shadow(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/passwd/shadow.5.en.html

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> from pprint import pprint

>>> result = asshadow(DATA)
>>> pprint(result, sort_dicts=True)
{'alice': {'account_expiration_date': '',
           'account_locked': False,
           'login': 'alice',
           'password_algorithm': 'sha512crypt',
           'password_hash': 'bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
           'password_inactivity_period': '',
           'password_last_changed': '10957',
           'password_max_age': '99999',
           'password_min_age': '0',
           'password_salt': '5H0QpwprRiJQR19Y',
           'password_warning_period': '7',
           'reserved': ''},
 'bin': {'account_expiration_date': '',
         'account_locked': True,
         'login': 'bin',
         'password_algorithm': None,
         'password_hash': None,
         'password_inactivity_period': '',
         'password_last_changed': '10957',
         'password_max_age': '99999',
         'password_min_age': '0',
         'password_salt': None,
         'password_warning_period': '7',
         'reserved': ''},
 'bob': {'account_expiration_date': '',
         'account_locked': False,
         'login': 'bob',
         'password_algorithm': 'sha512crypt',
         'password_hash': 'tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50',
         'password_inactivity_period': '',
         'password_last_changed': '10957',
         'password_max_age': '99999',
         'password_min_age': '0',
         'password_salt': 'P9zn0KwR',
         'password_warning_period': '7',
         'reserved': ''},
 'carol': {'account_expiration_date': '',
           'account_locked': True,
           'login': 'carol',
           'password_algorithm': 'md5crypt',
           'password_hash': 'SWlkjRWexrXYgc98F.',
           'password_inactivity_period': '',
           'password_last_changed': '10957',
           'password_max_age': '99999',
           'password_min_age': '0',
           'password_salt': '.QKDPc5E',
           'password_warning_period': '7',
           'reserved': ''},
 'daemon': {'account_expiration_date': '',
            'account_locked': True,
            'login': 'daemon',
            'password_algorithm': None,
            'password_hash': None,
            'password_inactivity_period': '',
            'password_last_changed': '10957',
            'password_max_age': '99999',
            'password_min_age': '0',
            'password_salt': None,
            'password_warning_period': '7',
            'reserved': ''},
 'dave': {'account_expiration_date': '',
          'account_locked': True,
          'login': 'dave',
          'password_algorithm': 'sha512crypt',
          'password_hash': 'MxaKfj3Z8F9G8wKz7LU0',
          'password_inactivity_period': '',
          'password_last_changed': '10957',
          'password_max_age': '99999',
          'password_min_age': '0',
          'password_salt': 'wXtY9ZoG',
          'password_warning_period': '7',
          'reserved': ''},
 'eve': {'account_expiration_date': '10988',
         'account_locked': True,
         'login': 'eve',
         'password_algorithm': None,
         'password_hash': None,
         'password_inactivity_period': '30',
         'password_last_changed': '10957',
         'password_max_age': '90',
         'password_min_age': '0',
         'password_salt': None,
         'password_warning_period': '5',
         'reserved': ''},
 'mallory': {'account_expiration_date': '',
             'account_locked': False,
             'login': 'mallory',
             'password_algorithm': None,
             'password_hash': None,
             'password_inactivity_period': '',
             'password_last_changed': '',
             'password_max_age': '',
             'password_min_age': '',
             'password_salt': None,
             'password_warning_period': '',
             'reserved': ''},
 'root': {'account_expiration_date': '',
          'account_locked': True,
          'login': 'root',
          'password_algorithm': None,
          'password_hash': None,
          'password_inactivity_period': '',
          'password_last_changed': '10957',
          'password_max_age': '99999',
          'password_min_age': '0',
          'password_salt': None,
          'password_warning_period': '7',
          'reserved': ''},
 'sys': {'account_expiration_date': '',
         'account_locked': True,
         'login': 'sys',
         'password_algorithm': None,
         'password_hash': None,
         'password_inactivity_period': '',
         'password_last_changed': '10957',
         'password_max_age': '99999',
         'password_min_age': '0',
         'password_salt': None,
         'password_warning_period': '7',
         'reserved': ''}}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = list[tuple[str, str, str, str, str, str, str, str, str]]
type result = dict[str, str | int | None | bool]
asshadow: Callable[[data], result]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `asshadow()` która przekształci dane:
#    - parametr: `records: list[tuple[str,...]]`
#    - zwraca: `dict[str, str | int | None | bool]`
# 2. Funkcja zwraca słownik z danymi dla każdego użytkownika:
#    - kluczem w słowniku jest `login` użytkownika
#    - wartością w słowniku jest słownik z danymi użytkownika
#    - przykład: {'alice': {...}, 'bob': {...}, 'carol': {...}}
# 3. Funkcja musi:
#    - podzielić pole hasła po `$` aby uzyskać modyfikator, algorytm, sól i hash
#    - ustalić wartości pól `account_locked`, `password_algorithm`, `password_salt`, `password_hash`
#    - nie konwertować `password_last_changed` na typ `date`, zostawić jak jest
#    - nie konwertować `password_min_age` na typ `int`, zostawić jak jest
#    - nie konwertować `password_max_age` na typ `int`, zostawić jak jest
#    - nie konwertować `password_warning_period` na typ `int`, zostawić jak jest
#    - nie konwertować `password_inactivity_period` na typ `int`, zostawić jak jest
#    - nie konwertować `account_expiration_date` na typ `date`, zostawić jak jest
#    - nie konwertować `reserved` na typ `str`, zostawić jak jest
# 4. Uruchom doctesty - wszystkie muszą się powieść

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
    # File: /etc/shadow
    ('root', '*', '10957', '0', '99999', '7', '', '', ''),
    ('daemon', '*', '10957', '0', '99999', '7', '', '', ''),
    ('bin', '*', '10957', '0', '99999', '7', '', '', ''),
    ('sys', '*', '10957', '0', '99999', '7', '', '', ''),
    ('alice', '$6$5H0QpwprRiJQR19Y$bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.', '10957', '0', '99999', '7', '', '', ''),
    ('bob', '$6$P9zn0KwR$tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50', '10957', '0', '99999', '7', '', '', ''),
    ('carol', '!$1$.QKDPc5E$SWlkjRWexrXYgc98F.', '10957', '0', '99999', '7', '', '', ''),
    ('dave', '!$6$wXtY9ZoG$MxaKfj3Z8F9G8wKz7LU0', '10957', '0', '99999', '7', '', '', ''),
    ('eve', '!!', '10957', '0', '90', '5', '30', '10988', ''),
    ('mallory', ' ', '', '', '', '', '', '', ''),
]

ALGORITHMS = {
    '1': 'md5crypt',
    '2a': 'bcrypt (Blowfish)',
    '2b': 'bcrypt (Blowfish)',
    '2x': 'bcrypt (Blowfish)',
    '2y': 'bcrypt (Blowfish)',
    '3': 'NTHASH',
    '5': 'sha256crypt',
    '6': 'sha512crypt',
    '7': 'scrypt',
    'y': 'yescrypt',
    '8': 'PBKDF2',
    'gy': 'gost-yescrypt',
    'md5': 'Solaris MD5',
    'sha1': 'PBKDF1 with SHA-1',
    '': 'DES',
}

# Oczekiwany wynik
# >>> asshadow(DATA, 'alice')
# {'alice': {'account_expiration_date': '',
#            'account_locked': False,
#            'login': 'alice',
#            'password_algorithm': 'sha512crypt',
#            'password_hash': 'bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
#            'password_inactivity_period': '',
#            'password_last_changed': '10957',
#            'password_max_age': '99999',
#            'password_min_age': '0',
#            'password_salt': '5H0QpwprRiJQR19Y',
#            'password_warning_period': '7',
#            'reserved': ''},
#  'bob': {'account_expiration_date': '',
#          'account_locked': False,
#          'login': 'bob',
#          'password_algorithm': 'sha512crypt',
#          'password_hash': 'tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50',
#          'password_inactivity_period': '',
#          'password_last_changed': '10957',
#          'password_max_age': '99999',
#          'password_min_age': '0',
#          'password_salt': 'P9zn0KwR',
#          'password_warning_period': '7',
#          'reserved': ''},
#  'carol': {'account_expiration_date': '',
#            'account_locked': True,
#            'login': 'carol',
#            'password_algorithm': 'md5crypt',
#            'password_hash': 'SWlkjRWexrXYgc98F.',
#            'password_inactivity_period': '',
#            'password_last_changed': '10957',
#            'password_max_age': '99999',
#            'password_min_age': '0',
#            'password_salt': '.QKDPc5E',
#            'password_warning_period': '7',
#            'reserved': ''},
# ...}

# Twoje rozwiązanie
def asshadow(records):
    """
    | Field       | Type         | Description                                                     |
    |-------------|--------------|-----------------------------------------------------------------|
    | login       | str          | login name, matching `/etc/passwd`                              |
    | password    | str          | encrypted password (see below for more details)                 |
    | last_change | date or None | days since 1970-01-01 when the password was changed             |
    | min_age     | int or None  | days before which password may not be changed                   |
    | max_age     | int or None  | days after which password must be changed                       |
    | warning     | int or None  | days before `max_age` to warn the user to change their password |
    | inactive    | int or None  | days after password expires that account is disabled            |
    | expiration  | date or None | days since 1970-01-01 when account will be disabled             |
    | reserved    | str or None  | this field is reserved for future use                           |

    Example:
    - alice:$6$wXtY9ZoG$MzaxvKfj3Z8F9G8wKz7LU0:18736:0:99999:7:::
    - [login]:[password]:[last_change]:[min_age]:[max_age]:[warning]:[inactive]:[expiration]:[reserved]

    Password field (split by `$`):
    - modifier
    - algorithm
    - salt
    - password hash

    Password algorithms [3]:
    - '1' - md5crypt
    - '2a' - bcrypt (Blowfish)
    - '2b' - bcrypt (Blowfish)
    - '2x' - bcrypt (Blowfish)
    - '2y' - bcrypt (Blowfish)
    - '3' - NTHASH
    - '5' - sha256crypt
    - '6' - sha512crypt
    - '7' - scrypt
    - 'y' - yescrypt
    - '8' - PBKDF2 with different implementations
    - 'gy' - gost-yescrypt
    - 'md5' - Solaris MD5
    - 'sha1' - PBKDF1 with SHA-1
    - none of the above - DES

    Password modifiers:

    | Modifier | Locked | Algorithm | Salt | Hash | Comment                                                   |
    |----------|--------|-----------|------|------|-----------------------------------------------------------|
    | ' '      | False  | None      | None | None | password not required to log in                           |
    | '*'      | True   | None      | None | None | password authentication disabled, can use `su` or SSH-key |
    | '!!'     | True   | None      | None | None | account inactivated by admin                              |
    | '!'      | True   | yes       | yes  | yes  | password authentication disabled, can use `su` or SSH-key |
    | ''       | False  | yes       | yes  | yes  | normal account                                            |

    Example:
    - !$6$wXtY9ZoG$MzaxvKfj3Z8F9G8wKz7LU0
    - [modifier]$[algorithm]$[salt]$[hash]

    - modifier: !
    - locked: True
    - algorithm: sha512crypt
    - salt: wXtY9ZoG
    - hash: MzaxvKfj3Z8F9G8wKz7LU0

    Result:
    ... result = {
    ...     'alice': {
    ...          'login': ...,
    ...          'password_algorithm': ...,
    ...          'password_salt': ...,
    ...          'password_hash': ...,
    ...          'password_last_changed': ...,
    ...          'password_min_age': ...,
    ...          'password_max_age': ...,
    ...          'password_warning_period': ...,
    ...          'password_inactivity_period': ...,
    ...          'account_expiration_date': ...,
    ...          'reserved': ...,
    ...          'account_locked': ...},
    ...      'bob': {...},
    ...      'carol': {...},
    ... }
    """
    ...

# Run Doctests
run_doctests(verbose=True)