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

>>> assert iscoroutinefunction(fetch)
>>> assert iscoroutine(fetch(''))

>>> assert iscoroutinefunction(check)
>>> assert iscoroutine(check(''))

>>> assert iscoroutinefunction(main)
>>> assert iscoroutine(main())

>>> asyncio.run(main())  # doctest: +NORMALIZE_WHITESPACE
[{'url': 'https://python3.info', 'license': True},
 {'url': 'https://python3.info/index.html', 'license': True},
 {'url': 'https://python3.info/about.html', 'license': False},
 {'url': 'https://python3.info/LICENSE.html', 'license': True}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Coroutine
check: Coroutine
main: Coroutine

# endregion

# Importy
import asyncio
from httpx import AsyncClient

# Treść zadania
# 1. Zdefiniuj:
#    - coroutine function `check()`
#    - coroutine function `main()`
# 2. Korutyna `check` powinna użyć korutyny `fetch()` aby ściągnąć html
# 3. Korutyna `check()` powinna sprawdzać czy string 'Matt Harasymczuk' jest w html
# 4. Korutyna `main()` powinna zaschedulować `check()` dla każdego URL w DATA
# 5. Korutyna `main()` powinna zwrócić zebrane wyniki jako list[dict], na przykład:
#    [{'url': 'https://python3.info', 'license': True},
#     {'url': 'https://python3.info/index.html', 'license': True},
#     {'url': 'https://python3.info/about.html', 'license': False},
#     {'url': 'https://python3.info/LICENSE.html', 'license': True}]
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    'https://python3.info',
    'https://python3.info/index.html',
    'https://python3.info/about.html',
    'https://python3.info/LICENSE.html',
]

async def fetch(url):
    return await AsyncClient().get(url)

# Twoje rozwiązanie
async def check(url):
    ...

async def main():
    ...

# Run Doctests
run_doctests(verbose=True)