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

>>> assert sys.version_info >= (3, 10), \
'Python has an is invalid version; expected: `3.10` or newer.'

>>> from inspect import iscoroutine, iscoroutinefunction
>>> import asyncio

>>> assert iscoroutinefunction(a)
>>> assert iscoroutinefunction(b)
>>> assert iscoroutinefunction(c)
>>> assert iscoroutine(a())
>>> assert iscoroutine(b())
>>> assert iscoroutine(c())

>>> async def main():
...     return await asyncio.gather(a(), b(), c())
>>>
>>> result = asyncio.run(main())
a: before
a: after
b: before
b: after
c: before
c: after
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Coroutine
a: Coroutine
b: Coroutine
c: Coroutine

# endregion

# Importy
import asyncio

# Treść zadania
# 1. Zdefiniuj coroutine function `a()`
#    która po uruchomieniu powinna
#       - wypisać: 'a: before'
#       - czekać: 1.0 sekundy
#       - wypisać: 'a: after'
# 2. Zdefiniuj coroutine function `b()`
#    która po uruchomieniu powinna
#       - wypisać: 'b: before'
#       - czekać: 0.5 sekundy
#       - wypisać: 'b: after'
# 3. Zdefiniuj coroutine function `c()`
#    która po uruchomieniu powinna
#       - wypisać: 'c: before'
#       - czekać: 1.5 sekundy
#       - wypisać: 'c: after'
# 4. Użyj funkcji `asyncio.sleep()`
# 5. Nie używaj słowa kluczowego `await` przed `sleep`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `asyncio.sleep()`
# endregion

# Twoje rozwiązanie
async def a():
    print('a: before')
    ...
    print('a: after')

async def b():
    print('b: before')
    ...
    print('b: after')

async def c():
    print('c: before')
    ...
    print('c: after')

# Run Doctests
run_doctests(verbose=True)