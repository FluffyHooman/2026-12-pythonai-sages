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

>>> def check(result):
...     assert result == [1, 2, 3], f'Result is {result}'

>>> Timer(INTERVAL, ping).start()
>>> Timer(INTERVAL*MAX+1, check, [result]).start()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
ping: Callable[[int], None]

# endregion

# Importy
from threading import Timer

# Treść zadania
# 1. Zdefiniuj funkcję `ping(n: int)` z opcjonalnym parametrem
#    `n: int`, który domyślnie jest 1
# 2. Funkcja `ping()` powinna dopisywać wartość `n` do `result`
# 3. Funkcja powinna być wywoływana co `INTERVAL`
# 4. Funkcja powinna być wywołana maksymalnie `MAX` razy
# 5. Użyj `Timer` z modułu `threading`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
INTERVAL = 0.1
MAX = 3
result = []

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)