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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> print(result)
firstname,lastname,age;Alice,Apricot,30
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type data = dict[str,str|int]
dumps: Callable[[data], str]
result: str

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `dumps()`, która serializuje Mapping do str:
#    - Argument: `obj: dict`
#    - Zwraca: `str`
# 2. Zdefiniuj `result: str` z wynikiem funkcji `dumps()` dla `DATA`
# 3. Wymagania niefunkcjonalne:
#    - Nie używaj `import` ani żadnych modułów
#    - Quoting: żadne
#    - Field Separator: `,`
#    - Record Separator: `;`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `[x for x in data]`
# - `str.join()`
# endregion

# Dane wejściowe
DATA = {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}

# Oczekiwany wynik
# >>> result
# firstname,lastname,age;Alice,Apricot,30

# Twoje rozwiązanie
def dumps(obj, /, *, fieldseparator=',', recordseparator=';'):
    ...

result = ...

# Run Doctests
run_doctests(verbose=True)