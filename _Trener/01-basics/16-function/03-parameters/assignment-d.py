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

>>> mylocals('Alice', 'Apricot')
{'firstname': 'Alice', 'lastname': 'Apricot'}

>>> mylocals('Bob', 'Blackthorn')
{'firstname': 'Bob', 'lastname': 'Blackthorn'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mylocals: Callable[[int, int], dict[str, int]]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `mylocals` z dwoma parametrami
# 2. Parametr `firstname` jest wymagany
# 3. Parametr `lastname` jest wymagany
# 4. Zwróć `firstname` i `lastname` jako `dict`,
#    przykład: {'firstname': 'Alice', 'lastname': 'Apricot'}
# 5. Nie używaj wbudowanej funkcji `locals()`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> mylocals('Alice', 'Apricot')
# {'firstname': 'Alice', 'lastname': 'Apricot'}

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)