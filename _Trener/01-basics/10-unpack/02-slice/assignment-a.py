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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'
>>> assert type(result1) is str, \
'Variable `result1` has an invalid type; expected: `str`.'
>>> result1
'Alice Apricot'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'
>>> assert type(result2) is str, \
'Variable `result2` has an invalid type; expected: `str`.'
>>> result2
'Bob Blackthorn'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'
>>> assert type(result3) is str, \
'Variable `result3` has an invalid type; expected: `str`.'
>>> result3
'Carol Corn'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'
>>> assert type(result4) is str, \
'Variable `result4` has an invalid type; expected: `str`.'
>>> result4
'Dave Durian'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'
>>> assert type(result5) is str, \
'Variable `result5` has an invalid type; expected: `str`.'
>>> result5
'Eve Elderberry'

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'
>>> assert type(result6) is str, \
'Variable `result6` has an invalid type; expected: `str`.'
>>> result6
'Mallory Melon'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: str
result2: str
result3: str
result4: str
result5: str
result6: str

# endregion

# Treść zadania
# 1. Z każdej zmiennej `DATA_*` usuń tytuł naukowy i stopnia wojskowego
# 2. Define `result1: str` z tekstem 'Alice Apricot' wyciętym z `DATA1`
# 3. Define `result2: str` z tekstem 'Bob Blackthorn' wyciętym z `DATA2`
# 4. Define `result3: str` z tekstem 'Carol Corn' wyciętym z `DATA3`
# 5. Define `result4: str` z tekstem 'Dave Durian' wyciętym z `DATA4`
# 6. Define `result5: str` z tekstem 'Eve Elderberry' wyciętym z `DATA5`
# 7. Define `result6: str` z tekstem 'Mallory Melon' wyciętym z `DATA6`
# 8. Użyj `slice` to wycięcia tekstu
# 10. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
EXAMPLE = 'lt. John Doe, PhD'
example = EXAMPLE[4:-5]
# 'John Doe'

DATA1 = 'prof. Alice Apricot'
DATA2 = 'Bob Blackthorn, PhD'
DATA3 = 'lt. col. Carol Corn, PhD-MD'
DATA4 = 'Dave Durian\t'
DATA5 = 'Eve Elderberry😐'
DATA6 = 'Mallory Melon\U0001F610'

# Oczekiwany wynik
# >>> result1
# 'Alice Apricot'
#
# >>> result2
# 'Bob Blackthorn'
#
# >>> result3
# 'Carol Corn'
#
# >>> result4
# 'Dave Durian'
#
# >>> result5
# 'Eve Elderberry'
#
# >>> result6
# 'Mallory Melon'

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...

# Run Doctests
run_doctests(verbose=True)