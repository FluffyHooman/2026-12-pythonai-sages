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

>>> assert isfunction(result), \
'Create result() function'

>>> assert isfunction(result(1, 2)), \
'result() should take two positional arguments'

>>> assert isfunction(result(a=1, b=2)), \
'result() should take two keyword arguments: a and b'

>>> assert isfunction(result(a=1, b=2)(lambda: ...)), \
'result() should return decorator which can take a function as arg'

>>> @result(a=1, b=2)
... def echo(text):
...     return text

>>> echo('hello')
'hello'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
result: Callable[[int,int], Callable]

# endregion

# Treść zadania
# 1. Zdefiniuj dekorator `result`
# 2. Dekorator powinien przyjmować `a` i `b` jako argumenty
# 2. Zdefiniuj `wrapper` z parametrami `*args` i `**kwargs`
# 3. Wrapper powinien wywoływać oryginalną funkcję z jej oryginalnymi
#    parametrami i zwracać jej wartość
# 4. Decorator powinien zwracać funkcję `wrapper`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def result():
    ...

# Run Doctests
run_doctests(verbose=True)