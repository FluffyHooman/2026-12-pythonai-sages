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

>>> assert isclass(Abspath), \
'Abspath should be a decorator class'

>>> assert Abspath(lambda: ...), \
'Abspath should take function as an argument'

>>> assert isinstance(Abspath(lambda: ...), Abspath), \
'Abspath() should return an object which is an instance of Abspath'

>>> @Abspath
... def display(path):
...     return str(path)

>>> current_dir = str(Path().cwd())
>>> display('myfile.txt').startswith(current_dir)
True
>>> display('myfile.txt').endswith('myfile.txt')
True
>>> display('/home/myuser/myfile.txt')  # Should pass regardless your OS
'/home/myuser/myfile.txt'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Abspath: type

# endregion

# Importy
from pathlib import Path

# Treść zadania
# 1. Przepisz dekorator-funkcję `abspath` jako dekorator-klasę `Abspath`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `path = Path(path).absolute()`
# endregion

# Dane wejściowe
def abspath(func):
    def wrapper(filepath):
        abspath = Path(filepath).absolute()
        return func(abspath)
    return wrapper

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)