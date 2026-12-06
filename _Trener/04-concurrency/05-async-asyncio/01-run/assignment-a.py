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

>>> assert iscoroutinefunction(a), \
'Object `a` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutinefunction(b), \
'Object `b` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutinefunction(c), \
'Object `c` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutinefunction(main), \
'Object `main` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutine(a()), \
'Object `a()` has an invalid type; expected: `coroutine`.'

>>> assert iscoroutine(b()), \
'Object `b()` has an invalid type; expected: `coroutine`.'

>>> assert iscoroutine(c()), \
'Object `c()` has an invalid type; expected: `coroutine`.'

>>> assert iscoroutine(main()), \
'Object `main()` has an invalid type; expected: `coroutine`.'

>>> asyncio.run(main())
a: before
b: before
c: before
b: after
a: after
c: after
['a', 'b', 'c']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Coroutine
main: Coroutine

# endregion

# Importy
import asyncio

# Treść zadania
# 1. Zdefiniuj:
#    - coroutine function `main()`
# 2. Po uruchomieniu coroutine powinna:
#    - wykonać korutyny a(), b() i c()
#    - zebrać ich zwracane wartości
#    - zwrócić wyniki
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
async def a():
    print('a: before')
    await asyncio.sleep(1.0)
    print('a: after')
    return 'a'

async def b():
    print('b: before')
    await asyncio.sleep(0.5)
    print('b: after')
    return 'b'

async def c():
    print('c: before')
    await asyncio.sleep(1.5)
    print('c: after')
    return 'c'

# Twoje rozwiązanie
def main():
    ...

# Run Doctests
run_doctests(verbose=True)