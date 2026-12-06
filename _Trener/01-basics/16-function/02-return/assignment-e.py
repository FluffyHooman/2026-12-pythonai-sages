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

>>> from inspect import isfunction

>>> assert mylocals is not Ellipsis, \
'Variable `mylocals` has an invalid value; assign result of your program to it.'

>>> assert isfunction(mylocals), \
'Object `mylocals` must be a function'

>>> mylocals()
{'firstname': 'Alice', 'lastname': 'Apricot'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mylocals: Callable[[], dict[str,str]]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `mylocals`
# 2. Funkcja powinna zwracać dict,
#    przykład: {'firstname': 'Alice', 'lastname': 'Apricot'}
# 3. Użyj zmiennych `firstname` i `lastname`
# 4. Nie używaj wbudowanej funkcji `locals()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> mylocals()
# {'firstname': 'Alice', 'lastname': 'Apricot'}

# Twoje rozwiązanie
def mylocals():
    firstname = 'Alice'
    lastname = 'Apricot'
    return ...

# Run Doctests
run_doctests(verbose=True)