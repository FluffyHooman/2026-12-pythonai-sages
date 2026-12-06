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

>>> from pathlib import Path
>>> content = Path(__file__).read_text()

>>> assert '%'+'H' not in content, \
'Value `%'+'H` was used; use `%I` for 12-hour clock.'

>>> assert '%'+'-H' not in content, \
'Value `%'+'H` was used; use `%I` for 12-hour clock.'

>>> assert '%'+'_H' not in content, \
'Value `%'+'H` was used; use `%I` for 12-hour clock.'

>>> assert '%'+'#H' not in content, \
'Value `%'+'H` was used; use `%I` for 12-hour clock.'

>>> assert '%'+'I' in content, \
'Value `%I` was not used; use `%I` for 12-hour clock.'

>>> assert '%'+'p' in content, \
'Value `%p` was not used; use `%p` for AM/PM.'

>>> result
'July 21, 1969 02:56:15 AM'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
from datetime import datetime

# Treść zadania
# 1. Zdefiniuj `result: str` z `DATA` w długim formacie amerykańskim
#    przykład: `July 21, 1969 02:56:15 AM`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = datetime(1969, 7, 21, 2, 56, 15)

# Oczekiwany wynik
# >>> result
# 'July 21, 1969 02:56:15 AM'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)