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

>>> assert type(result) is datetime, \
'Variable `result` has an invalid type; expected: `datetime`.'

>>> result
datetime.datetime(2000, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: datetime

# endregion

# Importy
from datetime import datetime, timezone

# Treść zadania
# 1. Przekonwertuj timestamp `DATA` do obiektu `datetime`
# 2. Użyj strefy czasowej UTC (podaj `tz=timezone.utc` do `fromtimestamp()`)
# 3. Zdefiniuj zmienną `result: datetime` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 946684800.0

# Oczekiwany wynik
# >>> result
# datetime.datetime(2000, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)