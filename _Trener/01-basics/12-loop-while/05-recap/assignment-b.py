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

>>> from statistics import mean

>>> type(result)
<class 'float'>

>>> result
3.5
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Importy
from unittest.mock import Mock

# Treść zadania
# 1. Stwórz dzienniczek ucznia, do którego użytkownik może dopisywać oceny
# 2. Pozwól użytkownikowi podawać oceny tak długo jak będzie chciał
# 3. Jeżeli użytkownik wcisnął Enter (bez wpisywania oceny),
#    zakończ wprowadzanie danych i przejdź do podsumowania
# 4. Do dzienniczka można dopisywać tylko takie oceny,
#    które znajdują się na skali ocen `GRADE_SCALE`
# 5. Na koniec wyświetl użytkownikowi średnią arytmetyczną dzienniczka
# 6. Wymagania niefunkcjonalne:
#    - Użytkownik zawsze wpisze tylko jedną ocenę na raz
#    - Użytkownik nie wpisze żadnych nieprawidłowych znaków lub dłuższych liczb
#    - Skorzystaj z funkcji `input()` tak jak normalnie
#    - `Mock` zasymuluje wpisanie liczb przez użytkownika
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Stop` or `Ctrl+C` kills infinite loop
# - `/` - true division operator
# - `while True` - infinite loop
# - `if ... else ...` - conditional
# - `not obj` - logically inverts object
# - `float(obj)` - convert obj to float
# - `x in obj` - membership operator
# - `list.append()` - add something at the end of a list
# - `break` - will exit the loop
# - `input(prompt)` - ask user the prompt and wait for answer
# - `input(prompt)` will return empty string (``''``), if user hit enter key without typing anything
# - `sum(iterable)` - sum of iterable
# - `len(object)` - length of an object
# - `mean = sum(...) / len(...)`
# endregion

# Dane wejściowe
GRADE_SCALE = (2.0, 3.0, 3.5, 4.0, 4.5, 5.0)

input = Mock(side_effect=['2', '2.5', '3', '3.5', '4', '5', '6', ''])

# Oczekiwany wynik
# >>> grades
# [2.0, 3.0, 3.5, 4.0, 5.0]
#
# >>> average
# 3.5

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)