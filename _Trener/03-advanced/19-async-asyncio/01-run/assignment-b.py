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

>>> assert iscoroutinefunction(worker), \
'Object `worker` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutinefunction(main), \
'Object `main` has an invalid type; expected: `coroutine function`.'

>>> assert iscoroutine(worker(None,0)), \
'Object `worker(None, 0)` has an invalid type; expected: `coroutine`.'

>>> assert iscoroutine(main()), \
'Object `main()` has an invalid type; expected: `coroutine`.'

>>> asyncio.run(main())
['a', 'b', 'c']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Coroutine
worker: Coroutine
main: Coroutine

# endregion

# Importy
import asyncio

# Treść zadania
# 1. Zdefiniuj:
#    - coroutine function `worker()`
#    - coroutine function `main()`
# 2. Korutyna `main()` powinna zaschedulować `worker()` 3 razy z parametrami:
#    - Pierwsze: name=a, sleep=1.0
#    - Drugie: name=b, sleep=0.5
#    - Trzecie: name=c, sleep=1.5
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
async def worker(name, sleep):
    await asyncio.sleep(sleep)
    return f'{name}'

async def main():
    ...

# Run Doctests
run_doctests(verbose=True)