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

>>> assert trigonometry(0) is not Ellipsis, \
'Variable `result` is empty; assign your result to it.'

>>> assert all(type(v) is not Ellipsis for v in trigonometry(0).values()), \
'All values in the result must not be empty Ellipsis `...`'

>>> from pprint import pprint

>>> result = trigonometry(180)
>>> pprint(result)
{'cos': np.float64(-1.0),
 'ctg': np.float64(-8165619676597685.0),
 'rad': np.float64(3.141592653589793),
 'sin': np.float64(1.2246467991473532e-16),
 'tan': inf}

>>> result = trigonometry(90)
>>> pprint(result)
{'cos': np.float64(6.123233995736766e-17),
 'ctg': inf,
 'rad': np.float64(1.5707963267948966),
 'sin': np.float64(1.0),
 'tan': np.float64(1.633123935319537e+16)}

>>> result = trigonometry(0)
>>> pprint(result)
{'cos': np.float64(1.0),
 'ctg': inf,
 'rad': np.float64(0.0),
 'sin': np.float64(0.0),
 'tan': np.float64(0.0)}

>>> result = trigonometry(np.pi)
>>> pprint(result)  # doctest: +ELLIPSIS
{'cos': np.float64(0.9984...),
 'ctg': np.float64(18.2195...),
 'rad': np.float64(0.0548...),
 'sin': np.float64(0.0548...),
 'tan': np.float64(0.0548...)}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
trigonometry: Callable[[int|float], dict[str, np.float64]]

# endregion

# Importy
import numpy as np

# Treść zadania
# 1. Zdefiniuj funkcję `trigonometry(angle_deg: int|float) -> dict`
# 2. Zwróć kąt w radianach oraz wartości funkcji trygonometrycznych (sin, cos, tg, ctg)
# 3. Ctg dla angle 180 oraz Tan dla 0 i 90 stopni ma wartość nieskończoną, zwróć `np.inf`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def trigonometry(angle_deg):
    return {
        'rad': ...,
        'sin': ...,
        'cos': ...,
        'tan': ...,
        'ctg': ...,
    }

# Run Doctests
run_doctests(verbose=True)