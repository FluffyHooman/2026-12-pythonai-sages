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

>>> result = User('Alice', 'Apricot')

>>> format(result, 'fullname')
'Alice Apricot'

>>> format(result, 'gdpr')
'Alice A.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
__format__: Callable[[object, str], str]

# endregion

# Treść zadania
# 1. Stwórz metodę `__format__()`
# 2. Metoda powinna zwracać:
#    - `fullname` - pełne imię i nazwisko użytkownika (np. `Alice Apricot`)
#    - `gdpr` - imię i pierwszą literę nazwiska z kropką (np. `Alice A.`)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> format(result, 'fullname')
# 'Alice Apricot'
#
# >>> format(result, 'gdpr')
# 'Alice A.'

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname

# Run Doctests
run_doctests(verbose=True)