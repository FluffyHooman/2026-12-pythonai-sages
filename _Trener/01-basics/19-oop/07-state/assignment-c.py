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

>>> from inspect import isclass, ismethod

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> user = User('Alice', 'Apricot')

>>> assert ismethod(user.login)
>>> assert ismethod(user.logout)
>>> assert ismethod(user.is_authenticated)
>>> assert ismethod(user.set_name)

>>> assert hasattr(user, 'firstname'), \
'Object `user` has an invalid attribute; expected: to have an attribute `firstname`.'

>>> assert hasattr(user, 'lastname'), \
'Object `user` has an invalid attribute; expected: to have an attribute `lastname`.'

>>> assert hasattr(user, 'authenticated'), \
'Object `user` has an invalid attribute; expected: to have an attribute `authenticated`.'

>>> assert user.firstname == 'Alice'
>>> assert user.lastname == 'Apricot'
>>> assert user.authenticated is False

>>> user.set_name('Mallory', 'Melon')
Traceback (most recent call last):
PermissionError: User is not authenticated

>>> assert user.firstname == 'Alice'
>>> assert user.lastname == 'Apricot'
>>> assert user.authenticated is False

>>> user.login()

>>> assert user.firstname == 'Alice'
>>> assert user.lastname == 'Apricot'
>>> assert user.authenticated is True

>>> user.set_name('Bob', 'Blackthorn')

>>> assert user.firstname == 'Bob'
>>> assert user.lastname == 'Blackthorn'
>>> assert user.authenticated is True

>>> user.logout()

>>> assert user.firstname == 'Bob'
>>> assert user.lastname == 'Blackthorn'
>>> assert user.authenticated is False

>>> user.set_name('Mallory', 'Melon')
Traceback (most recent call last):
PermissionError: User is not authenticated
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
set_name: Callable[[object, str, str], None]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `User`
# 2. Dodaj metodę `set_name()`:
#    - Argumenty: `firstname`, `lastname`
#    - Metoda sprawdza czy użytkownik jest uwierzytelniony
#    - Jeśli tak, to ustawia wartości pól instancji
#    - Jeśli nie, podnieś `PermissionError` z komunikatem 'User is not authenticated'
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.authenticated = False

    def login(self):
        self.authenticated = True

    def logout(self):
        self.authenticated = False

    def is_authenticated(self):
        if self.authenticated is True:
            return True
        else:
            return False

# Run Doctests
run_doctests(verbose=True)