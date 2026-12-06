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

>>> result = list(result)
>>> pprint(result)
[SystemAccount(uid=0, username='root'),
 SystemAccount(uid=1, username='daemon'),
 SystemAccount(uid=2, username='bin'),
 SystemAccount(uid=3, username='sys'),
 UserAccount(uid=1000, username='alice'),
 UserAccount(uid=1001, username='bob'),
 UserAccount(uid=1002, username='carol'),
 UserAccount(uid=1003, username='dave'),
 UserAccount(uid=1004, username='eve'),
 UserAccount(uid=1005, username='mallory')]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
SystemAccount: type
UserAccount: type
Account: type
result: list[object]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Iteruj po liniach w `DATA` i podziel linię po dwukropku
# 2. Stwórz klasę `Account`, która zwraca instancje klas
#    `UserAccount` lub `SystemAccount` w zależności od wartości pola UID
# 3. User ID (UID) to trzecie pole, np.
#    `root:x:0:0:root:/root:/bin/bash` to UID jest równy `0`
# 4. Jeżeli UID jest:
#    - poniżej 1000, to konto jest systemowe (`SystemAccount`)
#    - 1000 lub więcej, to konto użytkownika (`UserAccount`)
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.splitlines()`
# - `str.split()`
# - `str.strip()`
# - `map()`
# endregion

# Dane wejściowe
DATA = """# File: /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
alice:x:1000:1000:Alice:/home/alice:/bin/bash
bob:x:1001:1001:Bob:/home/bob:/bin/bash
carol:x:1002:1002:Carol:/home/carol:/bin/bash
dave:x:1003:1003:Dave:/home/dave:/bin/bash
eve:x:1004:1004:Eve:/home/eve:/bin/bash
mallory:x:1005:1005:Mallory:/home/mallory:/bin/bash
"""

@dataclass
class SystemAccount:
    uid: int
    username: str

@dataclass
class UserAccount:
    uid: int
    username: str

# Oczekiwany wynik
# >>> list(result)
# [SystemAccount(uid=0, username='root'),
#  SystemAccount(uid=1, username='daemon'),
#  SystemAccount(uid=2, username='bin'),
#  SystemAccount(uid=3, username='sys'),
#  UserAccount(uid=1000, username='alice'),
#  UserAccount(uid=1001, username='bob'),
#  UserAccount(uid=1002, username='carol'),
#  UserAccount(uid=1003, username='dave'),
#  UserAccount(uid=1004, username='eve'),
#  UserAccount(uid=1005, username='mallory')]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)