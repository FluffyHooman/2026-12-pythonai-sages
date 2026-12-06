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

>>> assert type(result) is pd.Series, \
'Variable `result` has an invalid type; expected: `pd.Series`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
2000-02-14   -0.5097
2000-02-15   -0.4381
2000-02-16   -1.2528
2000-02-17    0.7775
2000-02-18   -1.6139
2000-02-19   -0.2127
2000-02-20   -0.8955
2000-02-21    0.3869
2000-02-22   -0.5108
2000-02-23   -1.1806
2000-02-24   -0.0282
2000-02-25    0.4283
2000-02-26    0.0665
2000-02-27    0.3025
2000-02-28   -0.6343
2000-02-29   -0.3627
Freq: D, dtype: float64
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd
import numpy as np

# Treść zadania
# 1. Dany jest `DATA` z datami od 2000 roku
# 2. Zdefiniuj `result` z wartościami pomiędzy datami od 2000-02-14 do końca lutego 2000
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.Series.loc[]`
# endregion

# Dane wejściowe
np.random.seed(0)

DATA = pd.Series(
    data=np.random.randn(100),
    index=pd.date_range('2000-01-01', freq='D', periods=100))

# Oczekiwany wynik
# >>> result
# 2000-02-14   -0.5097
# 2000-02-15   -0.4381
# 2000-02-16   -1.2528
# 2000-02-17    0.7775
# 2000-02-18   -1.6139
# 2000-02-19   -0.2127
# 2000-02-20   -0.8955
# 2000-02-21    0.3869
# 2000-02-22   -0.5108
# 2000-02-23   -1.1806
# 2000-02-24   -0.0282
# 2000-02-25    0.4283
# 2000-02-26    0.0665
# 2000-02-27    0.3025
# 2000-02-28   -0.6343
# 2000-02-29   -0.3627
# Freq: D, dtype: float64

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)