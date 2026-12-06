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

>>> assert isfunction(mydecorator), \
'Create mydecorator() function'

>>> assert isfunction(mydecorator(True)), \
'mydecorator() should take one positional argument'

>>> assert isfunction(mydecorator(happy=True)), \
'mydecorator() should take one keyword argument'

>>> assert isfunction(mydecorator(happy=True)(lambda: ...)), \
'The result of mydecorator() should take function as an argument'

>>> @mydecorator(happy=False)
... def hello():
...     '''Hello Docstring'''
>>> hello.__name__
'hello'
>>> hello.__doc__
'Hello Docstring'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
mydecorator: Callable[[bool], Callable]

# endregion

# Importy
from functools import wraps

# Treść zadania
# 1. Użyj `functools.wraps` w odpowiednim miejscu
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def mydecorator(happy=True):
    def decorator(func):
        def wrapper(*args, **kwargs):
            return func(*args, **kwargs)
        return wrapper
    return decorator

# Run Doctests
run_doctests(verbose=True)