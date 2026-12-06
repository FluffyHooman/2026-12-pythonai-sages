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

>>> from timeit import timeit
>>> from inspect import isfunction
>>> import logging
>>> sys.setrecursionlimit(5000)

>>> assert type(_cache) is dict, \
'Variable `_cache` has an invalid type; expected: `dict`.'

>>> assert len(_cache) == 0, \
'Variable `_cache` has an invalid length; expected: `0`.'

>>> assert isfunction(cache), \
'Create cache() function'

>>> assert isfunction(cache(lambda: ...)), \
'cache() should take function as an argument'

>>> @cache
... def fn1(n):
...     if n == 0:
...         return 1
...     else:
...         return n * fn1(n - 1)

>>> def fn2(n):
...     if n == 0:
...         return 1
...     else:
...         return n * fn2(n - 1)

>>> def run():
...     cached = timeit(
...         stmt='fn1(500); fn1(400); fn1(450); fn1(350)',
...         globals=globals(),
...         number=1000)
...     uncached = timeit(
...         stmt='fn2(500); fn2(400); fn2(450); fn2(350)',
...         globals=globals(),
...         number=1000)
...     ratio = uncached / cached
...     logging.warning(f'Uncached: {uncached:.4f} seconds')
...     logging.warning(f'Cached:   {cached:.4f} seconds')
...     logging.warning(f'Faster:   {ratio:.1f} times')
>>>
>>> _ = run()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
cache: Callable[[Callable], Callable]

# endregion

# Treść zadania
# 1. Stwórz dekorator `@cache`
# 2. Decorator ma sprawdzać przed uruchomieniem funkcji, czy dla danego
#    argumentu wynik został już wcześniej obliczony:
#    - jeżeli tak, zwróć dane z `_cache`
#    - jeżeli nie, oblicz, zaktualizuj `_cache` i zwróć wartość
# 3. Sprawdź output doctestów, aby zobaczyć jak szybka jest wersja z cache
# 4. Uruchom doctesty - wszystkie muszą się powieść (poza trzema printami)

# Dane wejściowe
_cache = {}

# Twoje rozwiązanie
def cache(func):
    def wrapper(n):
        return func(n)
    return wrapper

# Run Doctests
run_doctests(verbose=True)