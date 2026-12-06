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
>>>
>>> def utcoffset(tz: ZoneInfo):
...     dt = datetime(2000, 1, 1)
...     return tz.utcoffset(dt).total_seconds()

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result1, ZoneInfo), \
'Variable `result1` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result1) == 0, \
'Variable `result1` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result2, ZoneInfo), \
'Variable `result2` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result2) == 0, \
'Variable `result2` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result3, ZoneInfo), \
'Variable `result3` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result3) == 0, \
'Variable `result3` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result4, ZoneInfo), \
'Variable `result4` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result4) == 0, \
'Variable `result4` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result5, ZoneInfo), \
'Variable `result5` has invalid type; expected `ZoneInfo`'

>>> assert utcoffset(result5) == 0, \
'Variable `result5` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result6, ZoneInfo), \
'Variable `result6` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result6) == 0, \
'Variable `result6` has an invalid timezone; check IANA Time Zone Database'

>>> assert 'result7' in globals(), \
'Variable `result7` is not defined; assign result of your program to it.'

>>> assert result7 is not Ellipsis, \
'Variable `result7` has an invalid value; assign result of your program to it.'

>>> assert isinstance(result7, ZoneInfo), \
'Variable `result7` has an invalid type; expected `ZoneInfo`.'

>>> assert utcoffset(result7) == 0, \
'Variable `result7` has an invalid timezone; check IANA Time Zone Database'

>>> type(result1)
<class 'zoneinfo.ZoneInfo'>

>>> type(result2)
<class 'zoneinfo.ZoneInfo'>

>>> type(result3)
<class 'zoneinfo.ZoneInfo'>

>>> type(result4)
<class 'zoneinfo.ZoneInfo'>

>>> type(result5)
<class 'zoneinfo.ZoneInfo'>

>>> type(result6)
<class 'zoneinfo.ZoneInfo'>

>>> type(result7)
<class 'zoneinfo.ZoneInfo'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: ZoneInfo
result2: ZoneInfo
result3: ZoneInfo
result4: ZoneInfo
result5: ZoneInfo
result6: ZoneInfo
result7: ZoneInfo

# endregion

# Importy
from zoneinfo import ZoneInfo

# Treść zadania
# 0. Jeżeli masz Windows to zainstaluj moduł `tzdata` (`python -m pip install tzdata`)
# 1. Zdefiniuj zmienną `result1: ZoneInfo` ze strefą czasową 'UTC'
# 2. Zdefiniuj zmienną `result2: ZoneInfo` ze strefą czasową 'GMT'
# 3. Zdefiniuj zmienną `result3: ZoneInfo` ze strefą czasową 'Etc/GMT+0'
# 4. Zdefiniuj zmienną `result4: ZoneInfo` ze strefą czasową 'Europe/London'
# 5. Zdefiniuj zmienną `result5: ZoneInfo` ze strefą czasową 'Greenwich'
# 6. Zdefiniuj zmienną `result6: ZoneInfo` ze strefą czasową 'Universal'
# 7. Zdefiniuj zmienną `result7: ZoneInfo` ze strefą czasową 'Zulu'
# 8. Użyj `zoneinfo`
# 9. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `zoneinfo`
# - https://en.wikipedia.org/wiki/List_of_tz_database_time_zones
# endregion

# Oczekiwany wynik
# >>> type(result1)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result2)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result3)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result4)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result5)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result6)
# <class 'zoneinfo.ZoneInfo'>
#
# >>> type(result7)
# <class 'zoneinfo.ZoneInfo'>

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...
result7 = ...

# Run Doctests
run_doctests(verbose=True)