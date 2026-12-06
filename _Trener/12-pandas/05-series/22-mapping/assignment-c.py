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

>>> assert type(result) is pd.Series, \
'Variable `result` has an invalid type; expected: `pd.Series`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result
0    Pana Twardowskiego III
1    Pana Twardowskiego III
2    Pana Twardowskiego III
3    Pana Twardowskiego III
4    Pana Twardowskiego III
5    Pana Twardowskiego III
6    Pana Twardowskiego III
7    Pana Twardowskiego III
8    Pana Twardowskiego III
9    Pana Twardowskiego III
dtype: str
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.Series

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Przekonwertuj `DATA` do `pd.Series`
# 2. Napisz funkcję czyszczącą dane
# 3. Funkcja przyjmuje jeden argument typu `str`
# 4. Funkcja zwraca oczyszczony tekst
# 5. Zaaplikuj funkcję na wszystkich elementach `pd.Series`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = pd.Series([
    'UL. Pana \tTWArdoWskIEGO 3',
    'ul Pana TwaRDOWSkiego III',
    '\tul. Pana Twardowskiego trzeciego',
    'ulicaPana Twardowskiego III',
    'Pana \nTWARDOWSKIEGO 3',
    'UL. Pana TWARDowsKIEGO III',
    'ULICA Pana TWARDOWSKIEGO III ',
    'ULICA. Pana TWARDowsKIEGO III',
    ' Pana Twardowskiego 3 ',
    'Pana\tTwardowskiego III ',
])

def clean(text: str) -> str:
    return (
        text

        # Convert to common format
        .lower()
        .strip()

        # Remove unwanted whitespaces
        .replace('\n', ' ')
        .replace('\t', ' ')
        .replace(' ', ' ')
        .replace('    ', ' ')
        .replace('   ', ' ')
        .replace('  ', ' ')
        .strip()

        # Remove unwanted special characters
        .replace('!', '')
        .replace('@', '')
        .replace('#', '')
        .replace('$', '')
        .replace('%', '')
        .replace('^', '')
        .replace('&', '')
        .replace('*', '')
        .replace('(', '')
        .replace(')', '')
        .replace('+', '')
        .replace('=', '')
        .replace('_', '')
        .replace('\\', '')
        .replace("'", '')
        .replace('"', '')
        .replace(',', '')
        .replace(';', '')
        .replace('.', '')
        .strip()

        # Remove unwanted fragments
        .removeprefix('ulica')
        .removeprefix('osiedle')
        .removeprefix('plac')
        .removeprefix('aleja')
        .removeprefix('ul ')
        .removeprefix('os ')
        .removeprefix('pl ')
        .removeprefix('al ')
        .strip()

        # Replace numbers
        .replace('trzeciego', 'III')
        .replace('drugiego', 'II')
        .replace('pierwszego', 'I')
        .replace('3', 'III')
        .replace('2', 'II')
        .replace('1', 'I')
        .strip()

        # Formatting output
        .title()
        .replace('Iii', 'III')
        .replace('Ii', 'II')
        .strip()
    )

# Oczekiwany wynik
# >>> result
# 0    Pana Twardowskiego III
# 1    Pana Twardowskiego III
# 2    Pana Twardowskiego III
# 3    Pana Twardowskiego III
# 4    Pana Twardowskiego III
# 5    Pana Twardowskiego III
# 6    Pana Twardowskiego III
# 7    Pana Twardowskiego III
# 8    Pana Twardowskiego III
# 9    Pana Twardowskiego III
# dtype: str

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)