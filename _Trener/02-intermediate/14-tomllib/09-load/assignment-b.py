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

>>> assert sys.version_info >= (3, 11), \
'Python has an is invalid version; expected: `3.11` or newer.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert result['hostname'] == '127.0.0.1'

>>> assert result['port'] == 5432
>>> assert result['username'] == 'mwatney'

>>> assert result['password'] == 'Ares3'

>>> assert result['database'] == 'nasa'

>>> from pathlib import Path
>>> Path(FILE).unlink(missing_ok=True)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|int]

# endregion

# Importy
import tomllib

# Treść zadania
# 1. Wczytaj konfigurację z `FILE`
# 2. Zdefiniuj `result: dict` z konfiguracją bazy danych
# 3. Użyj `tomllib.load()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `open(filename, mode='rb')`
# - `import tomllib`
# - `tomllib.load()`
# endregion

# Dane wejściowe
FILE = '_temporary.toml'

with open(FILE, mode='wb') as file:
    file.write(b"""
project = 'My App'
version = '1.0.0'

[database]
hostname = '127.0.0.1'
port = 5432
username = 'mwatney'
password = 'Ares3'
database = 'nasa'
""")

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)