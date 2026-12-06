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

>>> place1 = GeographicCoordinate(50.0, 120.0, 8000.0)
>>> place1
GeographicCoordinate(latitude=50.0, longitude=120.0, elevation=8000.0)

>>> place2 = GeographicCoordinate(22.0, 33.0, 44.0)
>>> place2
GeographicCoordinate(latitude=22.0, longitude=33.0, elevation=44.0)

>>> place1.latitude = 1.0
>>> place1.longitude = 2.0
>>> place1
GeographicCoordinate(latitude=1.0, longitude=2.0, elevation=8000.0)

>>> place2
GeographicCoordinate(latitude=22.0, longitude=33.0, elevation=44.0)

>>> GeographicCoordinate(90.0, 0.0, 0.0)
GeographicCoordinate(latitude=90.0, longitude=0.0, elevation=0.0)

>>> GeographicCoordinate(-90.0, 0.0, 0.0)
GeographicCoordinate(latitude=-90.0, longitude=0.0, elevation=0.0)

>>> GeographicCoordinate(0.0, +180.0, 0.0)
GeographicCoordinate(latitude=0.0, longitude=180.0, elevation=0.0)

>>> GeographicCoordinate(0.0, -180.0, 0.0)
GeographicCoordinate(latitude=0.0, longitude=-180.0, elevation=0.0)

>>> GeographicCoordinate(0.0, 0.0, +8848.0)
GeographicCoordinate(latitude=0.0, longitude=0.0, elevation=8848.0)

>>> GeographicCoordinate(0.0, 0.0, -10994.0)
GeographicCoordinate(latitude=0.0, longitude=0.0, elevation=-10994.0)

>>> GeographicCoordinate(-90.1, 0.0, 0.0)
Traceback (most recent call last):
ValueError: latitude is not between -90.0 and 90.0

>>> GeographicCoordinate(+90.1, 0.0, 0.0)
Traceback (most recent call last):
ValueError: latitude is not between -90.0 and 90.0

>>> GeographicCoordinate(0.0, -180.1, 0.0)
Traceback (most recent call last):
ValueError: longitude is not between -180.0 and 180.0

>>> GeographicCoordinate(0.0, +180.1, 0.0)
Traceback (most recent call last):
ValueError: longitude is not between -180.0 and 180.0

>>> GeographicCoordinate(0.0, 0.0, -10994.1)
Traceback (most recent call last):
ValueError: elevation is not between -10994.0 and 8848.0

>>> GeographicCoordinate(0.0, 0.0, +8848.1)
Traceback (most recent call last):
ValueError: elevation is not between -10994.0 and 8848.0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Validator: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zdefiniuj klasę `GeographicCoordinate`
# 2. Przy ustawianiu atrybutu sprawdź, czy wartość mieści się w dozwolonym zakresie:
#    - `latitude` jest między -90.0 a +90.0
#    - `longitude` jest między -180.0 a +180.0
#    - `elevation` jest między -10994.0 a +8848.0
# 3. Jeżeli wartość nie mieści się w dozwolonym zakresie od `min` do `max`,
#    podnieś `ValueError` z komunikatem 'ATTRIBUTE is not between MIN and MAX',
#    gdzie:
#    - `ATTRIBUTE` to nazwa ustawianego atrybutu
#    - `MIN` to minimalna dozwolona wartość
#    - `MAX` to maksymalna dozwolona wartość
# 4. Użyj deskryptory do sprawdzania zakresów przy każdej modyfikacji wartości
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> a = GeographicCoordinate(50.0, 120.0, 8000.0)
# >>> a
# GeographicCoordinate(latitude=50.0, longitude=120.0, elevation=8000.0)
#
# >>> GeographicCoordinate(90.1, 0.0, 0.0)
# Traceback (most recent call last):
# ValueError: latitude is not between -90.0 and 90.0
#
# >>> GeographicCoordinate(0.0, 180.1, 0.0)
# Traceback (most recent call last):
# ValueError: longitude is not between -180.0 and 180.0
#
# >>> GeographicCoordinate(0.0, 0.0, 8848.1)
# Traceback (most recent call last):
# ValueError: elevation is not between -10994.0 and 8848.0

# Twoje rozwiązanie
class Validator:
    min: float
    max: float

class Latitude(Validator):
    min = -90.0
    max = 90.0

class Longitude(Validator):
    min = -180.0
    max = 180.0

class Elevation(Validator):
    min = -10994.0
    max = 8848.0

@dataclass
class GeographicCoordinate:
    latitude: float = Latitude()
    longitude: float = Longitude()
    elevation: float = Elevation()

# Run Doctests
run_doctests(verbose=True)