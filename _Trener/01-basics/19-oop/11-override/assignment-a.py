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

>>> alice = User()
>>> alice.login()
User logged-in

>>> bob = Admin()
>>> bob.login()
Admin logged-in
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
Admin: type
login: Callable[[object], None]

# endregion

# Treść zadania
# 1. Użyj klasy `User`
# 2. Zmodyfikuj klasę `Admin` tak aby w metodzie `login()` wyświetlała `Admin logged-in`
# 3. Nie zmieniaj dziedziczenia
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class User:
    def login(self):
        print('User logged-in')

# Oczekiwany wynik
# >>> alice = User()
# >>> alice.login()
# User logged-in
#
# >>> bob = Admin()
# >>> bob.login()
# Admin logged-in

# Twoje rozwiązanie
class Admin(User):
    ...

# Run Doctests
run_doctests(verbose=True)