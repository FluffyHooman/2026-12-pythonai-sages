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

>>> assert 'echo' in globals(), \
'Variable `echo` is not defined; assign result of your program to it.'

>>> assert echo is not Ellipsis, \
'Variable `echo` has an invalid value; assign result of your program to it.'

>>> from inspect import isfunction
>>> assert isfunction(echo), \
'Object `echo` has an invalid type; expected: `function`.'

>>> def say_hello():
...    return 'hello'

>>> echo(say_hello)
hello
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type func = Callable[[], str]
echo: Callable[[func], None]

# endregion

# Treść zadania
# 1. Stwórz funkcję, która przyjmuje funkcję jako parametr i wypisuje wynik jej wywołania
# 2. Zdefiniuj funkcję `echo` z rozwiązaniem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> def say_hello():
# ...    return 'hello'
#
# >>> echo(say_hello)
# hello

# Twoje rozwiązanie
echo = ...

# Run Doctests
run_doctests(verbose=True)