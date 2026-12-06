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

# endregion

# Importy
import pandas as pd
import matplotlib.pyplot as plt

# Treść zadania
# 1. Z podanego powyżej adresu URL pobierz dane
# 2. Dla każdego gatunku
# 3. Dane stosunku `sepal_length` do `sepal_width` zwizualizuj w formie `scatter` za pomocą `matplotlib`
# 4. Każdy gatunek powinien mieć inny kolor
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `pd.groupby()`
# endregion

# Dane wejściowe
DATA = 'https://python3.info/_static/iris.csv'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)