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

>>> assert species is not Ellipsis, \
'Variable `species` has an invalid value; assign result of your program to it.'

>>> assert labels is not Ellipsis, \
'Variable `labels` has an invalid value; assign result of your program to it.'

>>> assert features is not Ellipsis, \
'Variable `features` has an invalid value; assign result of your program to it.'

>>> assert type(species) is np.ndarray, \
'Variable `species` has an invalid type; expected: `np.ndarray`.'

>>> assert type(features) is np.ndarray, \
'Variable `features` has an invalid type; expected: `np.ndarray`.'

>>> assert type(labels) is np.ndarray, \
'Variable `labels` has an invalid type; expected: `np.ndarray`.'

>>> assert species.dtype == np.dtype('<U10'), \
'Variable `species` has an invalid type; expected: `str`.'

>>> assert features.dtype is np.dtype('float64'), \
'Variable `features` has an invalid type; expected: `float`.'

>>> assert labels.dtype is np.dtype('int64'), \
'Variable `labels` has an invalid type; expected: `int`.'

>>> assert len(species) == 3, \
'Variable `species` has an invalid length; expected: `3`.'

>>> assert len(features) == 151, \
'Variable `features` has an invalid length; expected: `151`.'

>>> assert len(labels) == 151, \
'Variable `labels` has an invalid length; expected: `151`.'

>>> species
array(['setosa', 'versicolor', 'virginica'], dtype='<U10')

>>> features[:3]
array([[5.4, 3.9, 1.3, 0.4],
       [5.9, 3. , 5.1, 1.8],
       [6. , 3.4, 4.5, 1.6]])

>>> features[-3:]
array([[4.9, 2.5, 4.5, 1.7],
       [6.3, 2.8, 5.1, 1.5],
       [6.8, 3.2, 5.9, 2.3]])

>>> labels
array([0, 2, 1, 2, 1, 0, 1, 1, 0, 2, 2, 0, 0, 2, 2, 1, 2, 2, 2, 1, 0, 1,
       1, 0, 0, 0, 2, 2, 0, 2, 2, 0, 1, 1, 2, 2, 0, 1, 2, 1, 1, 1, 2, 2,
       0, 1, 1, 1, 1, 1, 2, 0, 2, 1, 0, 0, 0, 0, 1, 0, 1, 0, 1, 2, 0, 0,
       0, 0, 0, 0, 1, 0, 2, 0, 0, 1, 1, 2, 2, 1, 0, 2, 1, 0, 1, 0, 2, 1,
       0, 2, 0, 2, 1, 0, 2, 1, 1, 0, 0, 1, 2, 2, 2, 1, 0, 1, 1, 1, 2, 2,
       0, 2, 2, 0, 2, 1, 2, 0, 0, 1, 0, 2, 0, 2, 1, 2, 2, 2, 1, 0, 2, 1,
       0, 0, 2, 0, 2, 1, 1, 1, 0, 1, 1, 2, 0, 1, 1, 0, 2, 2, 2])
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
species: np.ndarray
features: np.ndarray
labels: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Wczytaj tekst z `DATA`
# 2. Zdefiniuj zmienne:
#    - `species: np.ndarray[str]` - pierwszy wiersz, kolumny 2, 3, 4
#    - `features: np.ndarray[float]` - wszystkie wiersze poza pierwszym, kolumny 0, 1, 2, 3
#    - `labels: np.ndarray[int]` - wszystkie wiersze poza pierwszym, kolumna 4
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 'https://python3.info/_static/iris-dirty.csv'

# Twoje rozwiązanie
species = ...
features = ...
labels = ...

# Run Doctests
run_doctests(verbose=True)