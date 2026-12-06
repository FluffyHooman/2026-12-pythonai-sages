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

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result  # doctest: +NORMALIZE_WHITESPACE
    mileage  consumption status
0    199340            2    old
1     43567            0  young
2    173685            0    old
3    117952            4    old
4    176963            5    old
5    152315            6    old
6     95939            8  young
7     97639           20  young
8     41993           17  young
9    122579           15    old
10    86293            4  young
11   186098            9    old
12   112420           10    old
13    48600            1  young
14   170584            1    old
15    52620            7  young
16    80186            9  young
17    17089            3  young
18   163302            6    old
19   150055           11    old
20   108631           14    old
21   101201           18    old
22    82457            0  young
23   137993           14    old
24   169876            3    old
25    67699           12  young
26    70608           10  young
27   168691           20    old
28     7877           11    new
29    83966            4  young
30   132943            6    old
31    73135            4  young
32   133568           15    old
33   179026           20    old
34   155747            3    old
35   108504           12    old
36    31921            4  young
37   131869           20    old
38    49811            8  young
39   199827           14    old
40   122144           15    old
41   183561           20    old
42    84665            3  young
43   119423           15    old
44    41504           13  young
45    49866           16  young
46   123031           17    old
47   125603            5    old
48    11723            9  young
49   174962            3    old
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd
import numpy as np

# Treść zadania
# 1. Zmodyfikuj `df: pd.DataFrame` (zestaw danych o samochodach)
# 2. Dodaj kolumnę `status` o wartościach:
#    - `new` jeżeli `mileage` od 0 do 10_000 km
#    - `young` jeżeli `mileage` od 10_000 km do 100_000 km
#    - `old` jeżeli `mileage` powyżej 100_000 km
# 3. Wszystkie przedziały włączają dolny zakres i wyłączają górny zakres
# 4. Nie używaj `pd.cut()` ani `pd.select()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.NA`
# - `DataFrame.loc[query, column] = value`
# - `DataFrame.between()`
# endregion

# Dane wejściowe
np.random.seed(0)

df = pd.DataFrame({
    'mileage': np.random.randint(0, 200_000, size=50),
    'consumption': np.random.randint(0, 21, size=50),
})

# Oczekiwany wynik
# >>> result
#     mileage  consumption status
# 0    199340            2    old
# 1     43567            0  young
# 2    173685            0    old
# 3    117952            4    old
# 4    176963            5    old
# 5    152315            6    old
# 6     95939            8  young
# 7     97639           20  young
# 8     41993           17  young
# 9    122579           15    old
# 10    86293            4  young
# 11   186098            9    old
# 12   112420           10    old
# 13    48600            1  young
# 14   170584            1    old
# 15    52620            7  young
# 16    80186            9  young
# 17    17089            3  young
# 18   163302            6    old
# 19   150055           11    old
# 20   108631           14    old
# 21   101201           18    old
# 22    82457            0  young
# 23   137993           14    old
# 24   169876            3    old
# 25    67699           12  young
# 26    70608           10  young
# 27   168691           20    old
# 28     7877           11    new
# 29    83966            4  young
# 30   132943            6    old
# 31    73135            4  young
# 32   133568           15    old
# 33   179026           20    old
# 34   155747            3    old
# 35   108504           12    old
# 36    31921            4  young
# 37   131869           20    old
# 38    49811            8  young
# 39   199827           14    old
# 40   122144           15    old
# 41   183561           20    old
# 42    84665            3  young
# 43   119423           15    old
# 44    41504           13  young
# 45    49866           16  young
# 46   123031           17    old
# 47   125603            5    old
# 48    11723            9  young
# 49   174962            3    old

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)