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

>>> assert isfunction(say_hello)
>>> assert isfunction(result)
>>> assert not hasattr(__name__, 'higher'), \
'Object `__name__` has an invalid attribute; expected: not to have `higher`.'

>>> say_hello()
'hello'

>>> result()
'hello'

>>> higher()
Traceback (most recent call last):
NameError: name 'higher' is not defined
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
higher: Callable[[Callable], Callable]
say_hello: Callable[[], str]
result: Callable[[], str]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `higher` z parametrem `func: Callable`
# 2. Wewnątrz `higher` zdefiniuj funkcję `lower`:
#    - funkcja przyjmuje dowolną ilość argumentów pozycyjnych `*args`
#    - funkcja przyjmuje dowolną ilość argumentów nazwanych `**kwargs`
#    - uruchamia funkcję `func` z `*args` i `**kwargs`
#    - zwraca wynik wywołania tego uruchomienia
# 3. Funkcja `higher` na końcu zwraca `lower`
# 4. Zdefiniuj funkcję `say_hello()`, która zwraca 'hello'
# 5. Zdefiniuj zmienną `result`, która jest wynikiem wywołania `higher(say_hello)`
# 6. Skasuj `higher` za pomocą słowa kluczowego `del`
# 7. Wywołaj `result`
# 8. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
def higher():
    ...

def say_hello():
    ...

# Oczekiwany wynik
# >>> say_hello()
# 'hello'
#
# >>> result()
# 'hello'
#
# >>> higher()
# Traceback (most recent call last):
# NameError: name 'higher' is not defined

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)