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
2000-01-07    0.9501
2000-01-08   -0.1514
2000-01-08   -0.1514
2000-01-09   -0.1032
2000-01-02    0.4002
2000-01-06   -0.9773
2000-01-10    0.4106
2000-01-09   -0.1032
2000-01-10    0.4106
2000-01-05    1.8676
2000-01-04    2.2409
2000-01-01    1.7641
dtype: float64
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd
import numpy as np

# Treść zadania
# 1. Zdefiniuj zmienną `result` z 125% losowych elementów z powtórzeniami z `DATA`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Series.sample(frac, replace)`
# endregion

# Dane wejściowe
np.random.seed(0)

DATA = pd.Series(
    data=np.random.randn(10),
    index=pd.date_range('2000-01-01', freq='D', periods=10))

# Oczekiwany wynik
# >>> result
# 2000-01-07    0.9501
# 2000-01-08   -0.1514
# 2000-01-08   -0.1514
# 2000-01-09   -0.1032
# 2000-01-02    0.4002
# 2000-01-06   -0.9773
# 2000-01-10    0.4106
# 2000-01-09   -0.1032
# 2000-01-10    0.4106
# 2000-01-05    1.8676
# 2000-01-04    2.2409
# 2000-01-01    1.7641
# dtype: float64

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)