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

>>> from inspect import isfunction
>>> assert isfunction(myzip)

>>> list(myzip(['a', 'b', 'c'], [1, 2, 3]))
[('a', 1), ('b', 2), ('c', 3)]

>>> dict(myzip(['a', 'b', 'c'], [1, 2, 3]))
{'a': 1, 'b': 2, 'c': 3}

>>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4]))
{'a': 1, 'b': 2, 'c': 3}

>>> dict(myzip(['a', 'b', 'c'], [1, 2, 3], strict=True))
{'a': 1, 'b': 2, 'c': 3}

>>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4]))
{'a': 1, 'b': 2, 'c': 3}

>>> dict(myzip(['a', 'b', 'c', 'd'], [1, 2, 3]))
{'a': 1, 'b': 2, 'c': 3}

>>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4], strict=True))
Traceback (most recent call last):
ValueError: myzip() argument 2 is longer than argument 1

>>> dict(myzip(['a', 'b', 'c', 'd'], [1, 2, 3], strict=True))
Traceback (most recent call last):
ValueError: myzip() argument 2 is shorter than argument 1
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
myzip: Callable[[tuple|list, tuple|list, bool], list[tuple]]

# endregion

# Treść zadania
# 1. Zaimplementuj własne rozwiązanie wbudowanej funkcji `zip()`
# 2. Zdefiniuj funkcję `myzip` z parametrami:
#    - `a: list|tuple` - pierwsza iterable
#    - `b: list|tuple` - drugie iterable
#    - `strict: bool` - flaga, domyślnie False
# 3. Nie waliduj argumentów i przyjmij, że użytkownik:
#    - zawsze poda argumenty poprawnych typów
#    - długość iterable będzie większa od 0
#    - użytkownik może podać tylko dwie iterable: `a`, `b`
# 4. Jeżeli `strict` jest `True` oraz `b` jest dłuższe niż `a` to podnieś
#    `ValueError` z komunikatem: 'myzip() argument 2 is longer than argument 1'
# 5. Jeżeli `strict` jest `True` oraz `b` jest krótsze niż `a` to podnieś
#    `ValueError` z komunikatem: 'myzip() argument 2 is shorter than argument 1'
# 6. Nie używaj wbudowanej funkcji `zip()`
# 7. Użyj słowa kluczowego `yield`
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `min()`
# - `len()`
# - `range()`
# - `list.append()`
# endregion

# Oczekiwany wynik
# >>> list(myzip(['a', 'b', 'c'], [1, 2, 3]))
# [('a', 1), ('b', 2), ('c', 3)]
#
# >>> dict(myzip(['a', 'b', 'c'], [1, 2, 3]))
# {'a': 1, 'b': 2, 'c': 3}
#
# >>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4]))
# {'a': 1, 'b': 2, 'c': 3}
#
# >>> dict(myzip(['a', 'b', 'c'], [1, 2, 3], strict=True))
# {'a': 1, 'b': 2, 'c': 3}
#
# >>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4]))
# {'a': 1, 'b': 2, 'c': 3}
#
# >>> dict(myzip(['a', 'b', 'c', 'd'], [1, 2, 3]))
# {'a': 1, 'b': 2, 'c': 3}
#
# >>> dict(myzip(['a', 'b', 'c'], [1, 2, 3, 4], strict=True))
# Traceback (most recent call last):
# ValueError: myzip() argument 2 is longer than argument 1
#
# >>> dict(myzip(['a', 'b', 'c', 'd'], [1, 2, 3], strict=True))
# Traceback (most recent call last):
# ValueError: myzip() argument 2 is shorter than argument 1

# Twoje rozwiązanie
def myzip(a, b, strict=False):
    ...

# Run Doctests
run_doctests(verbose=True)