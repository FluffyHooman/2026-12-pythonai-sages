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

>>> assert example is not Ellipsis, \
'Variable `example` has an invalid value; assign result of your program to it.'

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'

>>> assert 'result7' in globals(), \
'Variable `result7` is not defined; assign result of your program to it.'

>>> assert result7 is not Ellipsis, \
'Variable `result7` has an invalid value; assign result of your program to it.'

>>> assert type(example) is str, \
'Variable `example` has an invalid type; expected: `str`.'

>>> assert type(result1) is str, \
'Variable `result1` has an invalid type; expected: `str`.'

>>> assert type(result2) is str, \
'Variable `result2` has an invalid type; expected: `str`.'

>>> assert type(result3) is str, \
'Variable `result3` has an invalid type; expected: `str`.'

>>> assert type(result4) is str, \
'Variable `result4` has an invalid type; expected: `str`.'

>>> assert type(result5) is str, \
'Variable `result5` has an invalid type; expected: `str`.'

>>> assert type(result6) is str, \
'Variable `result6` has an invalid type; expected: `str`.'

>>> assert type(result7) is str, \
'Variable `result7` has an invalid type; expected: `str`.'

>>> example
'Pana Twardowskiego III'

>>> result1
'Pana Twardowskiego III'

>>> result2
'Pana Twardowskiego III'

>>> result3
'Pana Twardowskiego III'

>>> result4
'Pana Twardowskiego III'

>>> result5
'Pana Twardowskiego III'

>>> result6
'Pana Twardowskiego III'

>>> result7
'Pana Twardowskiego III'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: str
result2: str
result3: str
result4: str
result5: str
result6: str
result7: str

# endregion

# Treść zadania
# 1. Wykorzystaj metody `str` do oczyszczenia `DATA`
#    Oczekiwane: 'Pana Twardowskiego III'
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
EXAMPLE = 'UL. Pana \tTWArdoWskIEGO 3'

DATA1 = 'ulica Pana Twardowskiego III'
DATA2 = 'ul Pana Twardowskiego III'
DATA3 = 'ul. Pana Twardowskiego III'
DATA4 = 'Pana Twardowskiego 3'
DATA5 = ' Pana Twardowskiego III\t'
DATA6 = 'Pana\t Twardowskiego III'
DATA7 = 'Pana Twardowskiego III\n'

example = (
    EXAMPLE
    .upper()
    .replace('UL. ', '')
    .replace('\t', '')
    .strip()
    .title()
    .replace('3', 'III')
)

# Oczekiwany wynik
# >>> result1
# 'Pana Twardowskiego III'
#
# >>> result2
# 'Pana Twardowskiego III'
#
# >>> result3
# 'Pana Twardowskiego III'
#
# >>> result4
# 'Pana Twardowskiego III'
#
# >>> result5
# 'Pana Twardowskiego III'
#
# >>> result6
# 'Pana Twardowskiego III'
#
# >>> result7
# 'Pana Twardowskiego III'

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