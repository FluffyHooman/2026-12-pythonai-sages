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

>>> assert isinstance(result, str), \
'Result must be a str with: `file`, `directory` or `missing`'

>>> assert isinstance(abspath, Path), \
'Use Path class from pathlib library to create a filepath'

>>> current_directory = Path.cwd()
>>> assert str(current_directory) in str(abspath), \
'File Path must be absolute, check if you have current directory in path'

>>> result
'missing'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
abspath: Path
result: str

# endregion

# Importy
from pathlib import Path

# Treść zadania
# 1. Zdefiniuj `abspath` z przekonwertowanym `filename` do ścieżki bezwzględnej
# 2. Do `result` przypisz ciąg znaków:
#    - `file` jeżeli ścieżka jest plikiem
#    - `directory` jeżeli ścieżka jest katalogiem
#    - `missing` jeżeli ścieżka nie istnieje
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from pathlib import Path`
# - `Path.cwd()`
# - `Path()`
# - `Path.is_dir()`
# - `Path.is_file()`
# - `Path.exists()`
# endregion

# Dane wejściowe
FILENAME = 'myfile.txt'

# Twoje rozwiązanie
abspath = ...
result = ...

# Run Doctests
run_doctests(verbose=True)