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

>>> result
    mileage  consumption      type
0    199340            2       car
1     43567            0  electric
2    173685            0  electric
3    117952            4       car
4    176963            5       car
5    152315            6       car
6     95939            8       car
7     97639           20     truck
8     41993           17     truck
9    122579           15     truck
10    86293            4       car
11   186098            9       car
12   112420           10       car
13    48600            1  electric
14   170584            1  electric
15    52620            7       car
16    80186            9       car
17    17089            3       car
18   163302            6       car
19   150055           11     truck
20   108631           14     truck
21   101201           18     truck
22    82457            0  electric
23   137993           14     truck
24   169876            3       car
25    67699           12     truck
26    70608           10       car
27   168691           20     truck
28     7877           11     truck
29    83966            4       car
30   132943            6       car
31    73135            4       car
32   133568           15     truck
33   179026           20     truck
34   155747            3       car
35   108504           12     truck
36    31921            4       car
37   131869           20     truck
38    49811            8       car
39   199827           14     truck
40   122144           15     truck
41   183561           20     truck
42    84665            3       car
43   119423           15     truck
44    41504           13     truck
45    49866           16     truck
46   123031           17     truck
47   125603            5       car
48    11723            9       car
49   174962            3       car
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
# 2. Używając `pd.cut` dodaj kolumnę `type`:
#    - jeżeli `consumption` od 0 do 1 to `type` jest `electric`
#    - jeżeli `consumption` od 1 do 10 to `type` jest `car`
#    - jeżeli `consumption` od 10 do 100 to `type` jest `truck`
# 3. Wszystkie przedziały włączają dolny zakres i wyłączają górny zakres
# 4. Użyj funkcji `pd.cut()`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.DataFrame()`
# endregion

# Dane wejściowe
np.random.seed(0)

df = pd.DataFrame({
    'mileage': np.random.randint(0, 200_000, size=50),
    'consumption': np.random.randint(0, 21, size=50),
})

# Oczekiwany wynik
# >>> result
#     mileage  consumption      type
# 0    199340            2       car
# 1     43567            0  electric
# 2    173685            0  electric
# 3    117952            4       car
# 4    176963            5       car
# 5    152315            6       car
# 6     95939            8       car
# 7     97639           20     truck
# 8     41993           17     truck
# 9    122579           15     truck
# 10    86293            4       car
# 11   186098            9       car
# 12   112420           10       car
# 13    48600            1  electric
# 14   170584            1  electric
# 15    52620            7       car
# 16    80186            9       car
# 17    17089            3       car
# 18   163302            6       car
# 19   150055           11     truck
# 20   108631           14     truck
# 21   101201           18     truck
# 22    82457            0  electric
# 23   137993           14     truck
# 24   169876            3       car
# 25    67699           12     truck
# 26    70608           10       car
# 27   168691           20     truck
# 28     7877           11     truck
# 29    83966            4       car
# 30   132943            6       car
# 31    73135            4       car
# 32   133568           15     truck
# 33   179026           20     truck
# 34   155747            3       car
# 35   108504           12     truck
# 36    31921            4       car
# 37   131869           20     truck
# 38    49811            8       car
# 39   199827           14     truck
# 40   122144           15     truck
# 41   183561           20     truck
# 42    84665            3       car
# 43   119423           15     truck
# 44    41504           13     truck
# 45    49866           16     truck
# 46   123031           17     truck
# 47   125603            5       car
# 48    11723            9       car
# 49   174962            3       car

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)