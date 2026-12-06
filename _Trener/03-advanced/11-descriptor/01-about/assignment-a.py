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

>>> class Temperature:
...     kelvin = Kelvin()

>>> t = Temperature()
>>> t.kelvin = 1
>>> t.kelvin
1
>>> t.kelvin = -1
Traceback (most recent call last):
ValueError: Negative temperature
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Zdefiniuj klasę-deskryptor `Kelvin`, która zapewnia, że temperatura nie może być ujemna
# 2. Jeżeli temperatura jest ujemna, podnieś `ValueError` z komunikatem 'Negative temperature'
# 3. Użyj deskryptory do sprawdzania zakresów przy każdej modyfikacji wartości
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> class Temperature:
# ...     kelvin = Kelvin()
#
# >>> t = Temperature()
# >>> t.kelvin = 1
# >>> t.kelvin
# 1
# >>> t.kelvin = -1
# Traceback (most recent call last):
# ValueError: Negative temperature

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)