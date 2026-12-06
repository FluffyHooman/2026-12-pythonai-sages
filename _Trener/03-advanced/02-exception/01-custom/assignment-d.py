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

>>> isclass(User.DoesNotExist)
True
>>> issubclass(User.DoesNotExist, Exception)
True

>>> try:
...     user = login('alice', 'secret')
... except User.DoesNotExist:
...     print('User does not exist')
... except User.InvalidCredentials:
...     print('Invalid username and/or password')
... else:
...     print('User login')
User login

>>> try:
...     user = login('alice', 'invalid')
... except User.DoesNotExist:
...     print('User does not exist')
... except User.InvalidCredentials:
...     print('Invalid username and/or password')
... else:
...     print('User login')
Invalid username and/or password

>>> try:
...     user = login('bob', 'secret')
... except User.DoesNotExist:
...     print('User does not exist')
... except User.InvalidCredentials:
...     print('Invalid username and/or password')
... else:
...     print('User login')
Invalid username and/or password

>>> try:
...     user = login('bob', 'qwerty')
... except User.DoesNotExist:
...     print('User does not exist')
... except User.InvalidCredentials:
...     print('Invalid username and/or password')
... else:
...     print('User login')
User login
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
login: Callable[[str, str], object|Exception]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `login`
# 2. Jeżeli użytkownik o podanym `username` nie istnieje w `DATA`,
#    podnieś wyjątek `User.DoesNotExist`
# 3. Jeżeli użytkownik istnieje, ale hasło jest niepoprawne,
#    podnieś wyjątek `User.InvalidCredentials`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `class`
# - `pass`
# endregion

# Dane wejściowe
DATA = [
    {'username': 'alice', 'password': 'secret'},
    {'username': 'bob', 'password': 'qwerty'},
    {'username': 'carol', 'password': '123456'},
    {'username': 'dave', 'password': 'abc123'},
    {'username': 'eve', 'password': 'password1'},
    {'username': 'mallory', 'password': 'NULL'},
]

class User:
    def __init__(self, username):
        self.username = username

    def __str__(self):
        return f"User('{self.username}')"

    class DoesNotExist(Exception):
        pass

    class InvalidCredentials(Exception):
        pass

# Oczekiwany wynik
# >>> try:
# ...     user = login('alice', 'secret')
# ... except User.DoesNotExist:
# ...     print('Invalid username and/or password')
# ... else:
# ...     print('User login')
# User login
#
# >>> try:
# ...     user = login('alice', 'invalid')
# ... except User.DoesNotExist:
# ...     print('Invalid username and/or password')
# ... else:
# ...     print('User login')
# Invalid username and/or password

# Twoje rozwiązanie
def login(username, password):
    exist = any(user['username'] == username for user in DATA)
    authorized = any(user['username'] == username and user['password'] == password for user in DATA)
    return User(username)

# Run Doctests
run_doctests(verbose=True)