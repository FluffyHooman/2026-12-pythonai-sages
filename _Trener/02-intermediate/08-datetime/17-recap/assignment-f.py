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

# Referencje
# [1] Wikipedia. List of tz database time zones.
#     Retrieved: 2022-12-01
#     Year: 2022
#     URL: https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
# [2] IANA. Time Zone Database.
#     Retrieved: 2022-12-01
#     Year: 2022
#     URL: https://data.iana.org/time-zones/releases/
# [3] Time in Antarctica.
#     Retrieved: 2022-12-01
#     Year: 2022
#     URL: https://en.wikipedia.org/wiki/Time_in_Antarctica
# [4] Wyspa Króla Jerzego.
#     Retrieved: 2024-11-20
#     Year: 2024
#     URL: https://arctowski.aq/pl/wyspa-krola-jerzego/

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from datetime import datetime

>>> assert north_pole is not Ellipsis, \
'Variable `north_pole` has an invalid value; assign result of your program to it.'

>>> assert south_pole is not Ellipsis, \
'Variable `south_pole` has an invalid value; assign result of your program to it.'

>>> assert isinstance(north_pole, ZoneInfo), \
'Variable `north_pole` has invalid type, must be a ZoneInfo'

>>> assert isinstance(south_pole, ZoneInfo), \
'Variable `south_pole` has invalid type, must be a ZoneInfo'

>>> def utcoffset(tz: ZoneInfo):
...     dt = datetime(2000, 1, 1)
...     return tz.utcoffset(dt).total_seconds()
>>>
>>> assert utcoffset(north_pole) == 3600, \
'Invalid time zone, check IANA Time Zone Database'

>>> assert utcoffset(south_pole) == -10800, \
'Invalid time zone, check IANA Time Zone Database'

>>> type(north_pole)
<class 'zoneinfo.ZoneInfo'>

>>> type(south_pole)
<class 'zoneinfo.ZoneInfo'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
north_pole: ZoneInfo
south_pole: ZoneInfo

# endregion

# Importy
from zoneinfo import ZoneInfo

# Treść zadania
# 0. Jeżeli masz Windows to zainstaluj moduł `tzdata` (`python -m pip install tzdata`)
# 1. Stwórz obiekt `zoneinfo.ZoneInfo` z:
#    - North Pole
#    - South Pole (Henryk Arctowski Polish Antarctic Station)
# 2. Użyj:
#    - `List of tz database time zones` [1]
#    - `Time in Antarctica` [3]
#    - `Wyspa Króla Jerzego` [4]
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
# - https://data.iana.org/time-zones/releases/
# - https://en.wikipedia.org/wiki/Time_in_Antarctica
# - https://arctowski.aq/pl/wyspa-krola-jerzego/
# endregion

# Oczekiwany wynik
# >>> type(north_pole)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(south_pole)
# <class 'zoneinfo.ZoneInfo'>

# Twoje rozwiązanie
north_pole = ...
south_pole = ...

# Run Doctests
run_doctests(verbose=True)