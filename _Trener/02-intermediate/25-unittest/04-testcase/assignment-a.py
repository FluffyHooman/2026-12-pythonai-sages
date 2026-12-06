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

"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Rectangle: type
RectangleTest: type[TestCase]

# endregion

# Importy
from unittest import TestCase

# Treść zadania
# 1. Napisz testy jednostkowe dla `Rectangle`
# 2. Uruchom unittest - wszystkie muszą się powieść

# Dane wejściowe
class Rectangle:

    def __init__(self, a, b):
        self.side_a = a
        self.side_b = b

        if a <= 0 or b <= 0:
            raise ValueError('Side length must be positive')

    def area(self) -> int:
        return self.side_a * self.side_b

    def circumference(self) -> int:
        return (self.side_a + self.side_b) * 2

    def __str__(self):
        return f'Rectangle({self.side_a}, {self.side_b})'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)