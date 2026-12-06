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

# Treść zadania
# 1. Dokonano pomiarów z urządzeń temperatury
# 2. Wygeneruj listę `dict` z datami z ostatniego miesiąca oraz wartością pomiarów losowo 10-15 plus szum na poziomie 0.5 stopnia Celsiusza (wykorzystaj `np.gauss()`)
# 3. Mając do dyspozycji szereg czasowy, gdzie dla każdego dnia wykonano pomiar temperatury
# 4. Przedstaw na wykresie dane szeregu czasowego
# 5. Oś z datami przedstaw przekrzywioną o 45 stopni
# 6. Na osi y przedstawiaj tylko pełne `int`
# 7. Dodaj Colorbar ze skalą temperatur zimno-ciepło
# 8. Użyj kolorów niebieski (zimno), czerwony (ciepło)
# 9. Wykres ma mieć grid
# 10. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)