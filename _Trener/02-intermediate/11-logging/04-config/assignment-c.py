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

>>> from time import sleep
>>> sleep(0.1)

>>> from pathlib import Path
>>> file = Path(FILE)
>>> file.unlink(missing_ok=True)
"""
from doctest import testmod as run_doctests

# endregion

# Importy
import logging

# Treść zadania
# 1. Zmień wyjście logowania do pliku `FILE`
# 2. Use `logging` built-in module
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `logging.basicConfig()`
# endregion

# Dane wejściowe
FILE = '_temporary.log'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)