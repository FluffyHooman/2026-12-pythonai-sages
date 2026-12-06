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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result['Name']
0      Samantha Cristoforetti
1             Alexander Gerst
2            Andreas Mogensen
3              Luca Parmitano
4              Thomas Pesquet
5             Matthias Maurer
6             Rosemary Coogan
7               Sophie Adenot
8     Pablo Álvarez Fernández
9            Raphaël Liégeois
10               Marco Sieber
Name: Name, dtype: str
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `data: pd.DataFrame`
# 2. Zdefiniuj `result` z aktywnymi astronautami Europejskiej Agencji Kosmicznej
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `python -m pip install --upgrade lxml`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/european-astronaut-corps.html'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)