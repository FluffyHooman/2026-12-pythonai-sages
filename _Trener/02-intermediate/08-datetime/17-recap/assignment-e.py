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

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from datetime import datetime

>>> assert cape_canaveral is not Ellipsis, \
'Variable `cape_canaveral` has an invalid value; assign result of your program to it.'

>>> assert houston is not Ellipsis, \
'Variable `houston` has an invalid value; assign result of your program to it.'

>>> assert bajkonur is not Ellipsis, \
'Variable `bajkonur` has an invalid value; assign result of your program to it.'

>>> assert isinstance(cape_canaveral, ZoneInfo), \
'Variable `cape_canaveral` has invalid type, must be a ZoneInfo'

>>> assert isinstance(houston, ZoneInfo), \
'Variable `houston` has invalid type, must be a ZoneInfo'

>>> assert isinstance(bajkonur, ZoneInfo), \
'Variable `bajkonur` has invalid type, must be a ZoneInfo'

>>> def utcoffset(tz: ZoneInfo):
...     dt = datetime(2000, 1, 1)
...     return tz.utcoffset(dt).total_seconds()
>>>
>>> assert utcoffset(cape_canaveral) == -18000.0, \
'Invalid time zone, check IANA Time Zone Database'

>>> assert utcoffset(houston) == -21600.0, \
'Invalid time zone, check IANA Time Zone Database'

>>> assert utcoffset(bajkonur) == 18000, \
'Invalid time zone, check IANA Time Zone Database'

>>> type(cape_canaveral)
<class 'zoneinfo.ZoneInfo'>

>>> type(houston)
<class 'zoneinfo.ZoneInfo'>

>>> type(bajkonur)
<class 'zoneinfo.ZoneInfo'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
cape_canaveral: ZoneInfo
houston: ZoneInfo
bajkonur: ZoneInfo

# endregion

# Importy
from zoneinfo import ZoneInfo

# Treść zadania
# 0. Jeżeli masz Windows to zainstaluj moduł `tzdata` (`python -m pip install tzdata`)
# 1. Stwórz obiekt `zoneinfo.ZoneInfo` z:
#    - Cape Canaveral, FL, USA
#    - Houston, TX, USA
#    - Bajkonur Cosmodrome, Kazachstan
# 2. Użyj `List of tz database time zones` [1]
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
# - https://data.iana.org/time-zones/releases/
# endregion

# Oczekiwany wynik
# >>> type(cape_canaveral)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(houston)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(bajkonur)
# <class 'zoneinfo.ZoneInfo'>

# Twoje rozwiązanie
cape_canaveral = ...
houston = ...
bajkonur = ...

# Run Doctests
run_doctests(verbose=True)