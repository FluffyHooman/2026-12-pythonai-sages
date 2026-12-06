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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is bool, \
'Variable `result` has an invalid type; expected: `bool`.'

>>> result
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: bool

# Mocks
from unittest.mock import Mock
input = Mock(side_effect=['4'])  # Simulate users response: '4'

# endregion

# Treść zadania
# 1. Wczytaj liczbę od użytkownika
# 2. Użytkownika poda `int` i nie będzie próbował wprowadzać niepoprawnych danych
# 3. Zdefiniuj `result: bool` z wynikiem sprawdzania parzystości liczby wprowadzonej
# 4. Liczba jest parzysta, gdy dzielona modulo (`%`) przez 2 ma resztę równą 0
# 5. Nie używaj instrukcji `if`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `int()`
# - `%`
# - `==`
# - `%` has different meaning for `int` and `str`
# - `%` on `str` is overloaded as a string formatting
# - `%` on `int` is overloaded as a modulo division
# endregion

# Dane wejściowe
number = input('What is your number?: ')

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)