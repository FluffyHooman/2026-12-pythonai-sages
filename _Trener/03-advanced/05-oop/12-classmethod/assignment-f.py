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

>>> from inspect import isclass

>>> assert isclass(DateTime), \
'Object `DateTime` has an invalid type; expected: `class`.'

>>> assert isclass(UTC), \
'Object `UTC` has an invalid type; expected: `class`.'

>>> assert isclass(CET), \
'Object `CET` has an invalid type; expected: `class`.'

>>> assert isclass(CEST), \
'Object `CEST` has an invalid type; expected: `class`.'

>>> data = datetime(2000, 1, 2, 3, 4, 5, 6)
>>> utc = UTC.from_datetime(data)
>>> assert type(utc.year) is int
>>> assert type(utc.month) is int
>>> assert type(utc.day) is int
>>> assert type(utc.hour) is int
>>> assert type(utc.minute) is int
>>> assert type(utc.second) is int
>>> assert type(utc.tzinfo) is ZoneInfo
>>> assert utc.year == 2000
>>> assert utc.month == 1
>>> assert utc.day == 2
>>> assert utc.hour == 3
>>> assert utc.minute == 4
>>> assert utc.second == 5
>>> assert utc.microsecond == 6
>>> assert utc.tzinfo == ZoneInfo('Etc/UTC')

>>> data = datetime(2000, 1, 2, 3, 4, 5, 6)
>>> cet = CET.from_datetime(data)
>>> assert type(cet.year) is int
>>> assert type(cet.month) is int
>>> assert type(cet.day) is int
>>> assert type(cet.hour) is int
>>> assert type(cet.minute) is int
>>> assert type(cet.second) is int
>>> assert type(cet.tzinfo) is ZoneInfo
>>> assert cet.year == 2000
>>> assert cet.month == 1
>>> assert cet.day == 2
>>> assert cet.hour == 3
>>> assert cet.minute == 4
>>> assert cet.second == 5
>>> assert cet.microsecond == 6
>>> assert cet.tzinfo == ZoneInfo('Etc/GMT-1')

>>> data = datetime(2000, 1, 2, 3, 4, 5, 6)
>>> cest = CEST.from_datetime(data)
>>> assert type(cest.year) is int
>>> assert type(cest.month) is int
>>> assert type(cest.day) is int
>>> assert type(cest.hour) is int
>>> assert type(cest.minute) is int
>>> assert type(cest.second) is int
>>> assert type(cest.tzinfo) is ZoneInfo
>>> assert cest.year == 2000
>>> assert cest.month == 1
>>> assert cest.day == 2
>>> assert cest.hour == 3
>>> assert cest.minute == 4
>>> assert cest.second == 5
>>> assert cest.microsecond == 6
>>> assert cest.tzinfo == ZoneInfo('Etc/GMT-2')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
DateTime: type
from_datetime: Callable[[type, datetime], object]

# endregion

# Importy
from datetime import datetime
from zoneinfo import ZoneInfo

# Treść zadania
# 1. Zmodyfikuj klasę `DateTime`
# 2. Zdefiniuj classmethod `from_datetime()`:
#    - parametr `dt: datetime`, przykład: datetime(2000, 1, 2, 3, 4, 5, 6)
#    - zwraca instancję klasy na której została wykonana
# 3. Użyj `tzinfo = ZoneInfo(cls.tzname)`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `zoneinfo.ZoneInfo()`
# - `datetime.datetime()`
# endregion

# Oczekiwany wynik
# >>> data = datetime(2000, 1, 2, 3, 4, 5, 6)
# >>> result = UTC.from_datetime(data)
# >>>
# >>> result.year
# 2000
# >>> result.month
# 1
# >>> result.day
# 2
# >>> result.hour
# 3
# >>> result.minute
# 4
# >>> result.second
# 5
# >>> result.microsecond
# 6
# >>> result.tzinfo
# ZoneInfo('Etc/UTC')

# Twoje rozwiązanie
class DateTime:
    tzname: str

    def __init__(self, year, month, day, hour, minute, second, microsecond, tzinfo):
        self.year = year
        self.month = month
        self.day = day
        self.hour = hour
        self.minute = minute
        self.second = second
        self.microsecond = microsecond
        self.tzinfo = tzinfo

    @classmethod
    def from_datetime(cls, dt: datetime):
        ...

class UTC(DateTime):
    tzname = 'Etc/UTC'

class CET(DateTime):
    tzname = 'Etc/GMT-1'

class CEST(DateTime):
    tzname = 'Etc/GMT-2'

# Run Doctests
run_doctests(verbose=True)