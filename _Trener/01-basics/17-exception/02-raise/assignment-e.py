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

>>> login('alice', 'secret')
User logged-in

>>> login('invalid', 'secret')
Traceback (most recent call last):
PermissionError: Invalid username and/or password

>>> login('alice', 'invalid')
Traceback (most recent call last):
PermissionError: Invalid username and/or password

>>> login('invalid', 'invalid')
Traceback (most recent call last):
PermissionError: Invalid username and/or password
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
login: Callable[[str,str], None|Exception]

# endregion

# Treść zadania
# 1. Sprawdź username i password przekazane do funkcji `login`
# 2. Wypisz 'User logged-in' jeżeli username jest 'alice' i hasło jest 'secret'
# 3. Jeżeli którakolwiek wartość jest inna, to podnieś wyjątek
#    `PermissionError` z komunikatem 'Invalid username and/or password'
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `not in`
# - `raise`
# - `if`
# endregion

# Oczekiwany wynik
# >>> login('alice', 'secret')
# User logged-in
#
# >>> login('invalid', 'secret')
# Traceback (most recent call last):
# PermissionError: Invalid username and/or password
#
# >>> login('alice', 'invalid')
# Traceback (most recent call last):
# PermissionError: Invalid username and/or password
#
# >>> login('invalid', 'invalid')
# Traceback (most recent call last):
# PermissionError: Invalid username and/or password

# Twoje rozwiązanie
def login(username, password):
    ...

# Run Doctests
run_doctests(verbose=True)