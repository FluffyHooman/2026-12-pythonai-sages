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

>>> assert data is not Ellipsis, \
'Variable `data` has an invalid value; assign result of your program to it.'

>>> assert type(data) is np.ndarray, \
'Variable `data` has an invalid type; expected: `np.ndarray`.'

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is np.bool, \
'Variable `result1` has an invalid type; expected: `np.bool`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is np.bool, \
'Variable `result2` has an invalid type; expected: `np.bool`.'

>>> data
array([ True, False, False, False, False, False, False, False,  True])

>>> result1
np.False_

>>> result2
np.True_
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
data: np.ndarray
result1: np.ndarray
result2: np.ndarray

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Ustaw ziarno losowości na zero
# 3. Sprawdź parzyste elementy `DATA`, które są mniejsze od 50 i wynik zapisz do `data`
# 4. Sprawdź czy wszystkie `result` spełniają ten warunek, wynik zapisz do `result_all`
# 5. Sprawdź czy jakakolwiek `result` spełnia ten warunek, wynik zapisz do `result_any`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
np.random.seed(0)

DATA = np.random.randint(0, 100, size=9)

# Twoje rozwiązanie
data = ...
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)