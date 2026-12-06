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

>>> assert isclass(MyDecorator), \
'MyDecorator should be a decorator class'

>>> assert MyDecorator(lambda: ...), \
'Object `MyDecorator` has an invalid argument; expected: function as an argument.'

>>> assert isinstance(MyDecorator(lambda: ...), MyDecorator), \
'Calling `MyDecorator()` should return an object which is an instance of MyDecorator.'

>>> @MyDecorator
... def echo(text):
...     return text

>>> echo('hello')
'hello'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
MyDecorator: type

# endregion

# Treść zadania
# 1. Stwórz dekorator klasę `MyDecorator`
# 2. `MyDecorator` powinien mieć `__init__`, który przyjmuje funkcję jako argument
# 3. `MyDecorator` powinien mieć `__call__` z parametrami: `*args` i `**kwargs`
# 4. `__call__` powinien wywoływać udekorowaną funkcję z parametrami i zwracać jej wartość
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)