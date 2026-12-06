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

>>> from inspect import isclass

>>> assert isclass(Account), \
'Object `Account` has an invalid type; expected: `class`.'

>>> assert isclass(SystemAccount), \
'Object `SystemAccount` has an invalid type; expected: `class`.'

>>> assert isclass(UserAccount), \
'Object `UserAccount` has an invalid type; expected: `class`.'

>>> data = 'root:x:0:0:root:/root:/bin/bash'
>>> admin = SystemAccount.from_passwd(data)
>>> assert type(admin.username) is str
>>> assert type(admin.password) is str
>>> assert type(admin.uid) is int
>>> assert type(admin.gid) is int
>>> assert type(admin.comment) is str
>>> assert type(admin.home) is str
>>> assert type(admin.shell) is str
>>> assert admin.username == 'root'
>>> assert admin.password == 'x'
>>> assert admin.uid == 0
>>> assert admin.gid == 0
>>> assert admin.comment == 'root'
>>> assert admin.home == '/root'
>>> assert admin.shell == '/bin/bash'

>>> data = 'alice:x:1000:1000:Alice:/home/alice:/bin/bash'
>>> user = UserAccount.from_passwd(data)
>>> assert type(user.username) is str
>>> assert type(user.password) is str
>>> assert type(user.uid) is int
>>> assert type(user.gid) is int
>>> assert type(user.comment) is str
>>> assert type(user.home) is str
>>> assert type(user.shell) is str
>>> assert user.username == 'alice'
>>> assert user.password == 'x'
>>> assert user.uid == 1000
>>> assert user.gid == 1000
>>> assert user.comment == 'Alice'
>>> assert user.home == '/home/alice'
>>> assert user.shell == '/bin/bash'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Account: type
from_passwd: Callable[[type, str], object]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `Account`
# 2. Zdefiniuj classmethod `from_passwd()`:
#    - parametr `line: str`, przykład: 'root:x:0:0:root:/root:/bin/bash'
#    - zwraca instancję klasy na której została wykonana
# 3. Atrybuty `uid` i `gid` muszą być int
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.split()`
# - `int()`
# endregion

# Oczekiwany wynik
# >>> data = 'root:x:0:0:root:/root:/bin/bash'
# >>> result = SystemAccount.from_passwd(data)
# >>>
# >>> result.username
# 'root'
# >>> result.password
# 'x'
# >>> result.uid
# 0
# >>> result.gid
# 0
# >>> result.comment
# 'root'
# >>> result.home
# '/root'
# >>> result.shell
# '/bin/bash'

# Twoje rozwiązanie
class Account:
    def __init__(self, username, password, uid, gid, comment, home, shell):
        self.username = username
        self.password = password
        self.uid = uid
        self.gid = gid
        self.comment = comment
        self.home = home
        self.shell = shell

    @classmethod
    def from_passwd(cls, line: str):
        ...

class SystemAccount(Account):
    pass

class UserAccount(Account):
    pass

# Run Doctests
run_doctests(verbose=True)