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

>>> cwd = Path.cwd()

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result, Path), \
'Variable `result` has invalid type; expected: `Path`.'

>>> assert result == cwd, \
'Variable `result` has invalid value; expected current working directory path.'

>>> assert result == Path.cwd(), \
'Variable `result` has invalid value; expected current working directory path.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: Path

# endregion

# Importy
from pathlib import Path

# Treść zadania
# 1. Utwórz obiekt Path dla bieżącego katalogu roboczego
# 2. Zdefiniuj zmienną `result: Path` z rozwiązaniem
# 3. Use `pathlib` built-in module
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pathlib.Path()`
# - `Path.cwd()`
# endregion

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)