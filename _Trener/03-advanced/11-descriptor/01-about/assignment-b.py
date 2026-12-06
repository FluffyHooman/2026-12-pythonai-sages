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

>>> alice = User('Alice', 'Apricot', age=30, height=170.0, weight=55.5)

>>> bob = User('Bob', 'Blackthorn', age=-1, height=170.0, weight=55.5)
Traceback (most recent call last):
ValueError: age is not between 0 and 130

>>> carol = User('Carol', 'Corn', age=30, height=-1, weight=55.5)
Traceback (most recent call last):
ValueError: height is not between 150 and 220

>>> dave = User('Dave', 'Durian', age=30, height=170.0, weight=-1)
Traceback (most recent call last):
ValueError: weight is not between 50 and 150
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
ValueRange: type
User: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zdefiniuj klasę-deskryptor `ValueRange`,
#    która zapewnia, że wartość mieści się w określonym zakresie od `min` do `max`
# 2. Parametry `min` i `max` powinny być przekazywane przy tworzeniu deskryptora
# 3. Jeżeli wartość jest poza zakresem,
#    podnieś `ValueError` z komunikatem 'ATTRIBUTE is not between MIN and MAX',
#    gdzie:
#    - `ATTRIBUTE` to nazwa ustawianego atrybutu
#    - `MIN` to minimalna dozwolona wartość
#    - `MAX` to maksymalna dozwolona wartość
# 4. Ustawianie atrybutu `User` powinno wywołać sprawdzenie zakresu
#    - dla `age` od 0 do 130
#    - dla `height` od 150 do 220
#    - dla `weight` od 50 do 150
# 5. Użyj deskryptory do sprawdzania zakresów przy każdej modyfikacji wartości
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot', age=30, height=170.0, weight=55.5)
#
# >>> bob = User('Bob', 'Blackthorn', age=-1, height=170.0, weight=55.5)
# Traceback (most recent call last):
# ValueError: age is not between 0 and 130
#
# >>> carol = User('Carol', 'Corn', age=30, height=-1, weight=55.5)
# Traceback (most recent call last):
# ValueError: height is not between 150 and 220
#
# >>> dave = User('Dave', 'Durian', age=30, height=170.0, weight=-1)
# Traceback (most recent call last):
# ValueError: weight is not between 50 and 150

# Twoje rozwiązanie
@dataclass
class ValueRange:
    min: float
    max: float

@dataclass
class User:
    firstname: str
    lastname: str
    age: int
    height: float
    weight: float

# Run Doctests
run_doctests(verbose=True)