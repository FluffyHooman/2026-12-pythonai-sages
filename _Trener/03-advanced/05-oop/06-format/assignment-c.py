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

>>> result = Temperature(309.75)

>>> format(result, 'Celsius')
'36.6 °C'

>>> format(result, 'Fahrenheit')
'97.9 °F'

>>> format(result, 'Kelvin')
'309.8 K'

>>> format(result, 'celsius')
'36.6 °C'

>>> format(result, 'fahrenheit')
'97.9 °F'

>>> format(result, 'kelvin')
'309.8 K'

>>> format(result, 'C')
'36.6 °C'

>>> format(result, 'F')
'97.9 °F'

>>> format(result, 'K')
'309.8 K'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
__format__: Callable[[object, str], str]

# endregion

# Treść zadania
# 1. Stwórz metodę `__format__()`
# 2. Metoda powinna zwracać:
#    - `C` lub `Celsius` lub `celsius` - temperaturę w stopniach Celsjusza
#    - `F` lub `Fahrenheit` lub `fahrenheit` - temperaturę w stopniach Fahrenheita
#    - `K` lub `Kelvin` lub `kelvin` - temperaturę w stopniach Kelvina
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result = Temperature(309.75)
#
# >>> format(result, 'Celsius')
# '36.6 °C'
#
# >>> format(result, 'Fahrenheit')
# '97.9 °F'
#
# >>> format(result, 'Kelvin')
# '309.8 K'
#
# >>> format(result, 'celsius')
# '36.6 °C'
#
# >>> format(result, 'fahrenheit')
# '97.9 °F'
#
# >>> format(result, 'kelvin')
# '309.8 K'
#
# >>> format(result, 'C')
# '36.6 °C'
#
# >>> format(result, 'F')
# '97.9 °F'
#
# >>> format(result, 'K')
# '309.8 K'

# Twoje rozwiązanie
class Temperature:
    def __init__(self, absolute):
        self.absolute = absolute

    def to_celsius(self):
        """Returns temperature to Celsius (°C)"""
        return self.absolute - 273.15

    def to_fahrenheit(self):
        """Returns temperature to Fahrenheit (°F)"""
        return (self.absolute - 273.15) * 9/5 + 32

    def to_kelvin(self):
        """Returns temperature to Kelvin (K)"""
        return self.absolute

# Run Doctests
run_doctests(verbose=True)