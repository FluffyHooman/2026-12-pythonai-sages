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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> import numpy as np
>>> np.random.seed(0)

>>> result((0,0), std=0.2)  # doctest: +SKIP
(0.2576369506310926, 0.2898891217399542)

>>> result((0,0))  # doctest: +SKIP
(0.2576369506310926, 0.2898891217399542)

>>> result((2,5), std=10)  # doctest: +SKIP
(14.881847531554628, 19.494456086997708)

>>> result((2,5), std=(0.1, 12))  # doctest: +SKIP
(2.1288184753155464, 22.393347304397253)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type point = tuple[int,int]
result: Callable[[point, point], point]

# endregion

# Treść zadania
# 1. Wygeneruj 100 losowych punktów:
#    - rozkład Gaussa o średniej 0
#    - o odchyleniu standardowym równym 0.2
# 2. Punkty muszą być wylosowane wokół dwóch wybranych punktów (`A = (0, 1)`, `B = (2, 4)`).
# 3. Funkcja musi przechodzić `doctest`
# 4. Wyrysuj te punkty na wykresie (możesz użyć funkcji `plt.axis('equal')` żeby osie wykresu były w tej samej skali).
# 5. Punkt A i punkty wygenerowane na jego podstawie wyrysuj kolorem czerwonym
# 6. punkt B i punkty wygenerowane na jego podstawie wyrysuj kolorem niebieskim
# 7. Możesz do tego celu napisać funkcję `plot_point(point, color)`, która przyjmuje punkt (dwuelementowy tuple, lub listę, z czego pierwszy element to współrzędna x, a druga to y), i kolor i doda ten punkt do aktualnie aktywnego rysunku.
# 8. Korzystając z funkcji napisanej w ćwiczeniu powyżej oblicz odległość od każdego z punktów do punktów A i B
# 9. Na podstawie tej odległości zaklasyfikuj te punkty
#    - jeżeli punkt jest bliżej punktu A to należy do zbioru A
#    - jeżeli jest bliżej do zbioru B to należy do zbioru B
# 10. Narysuj nowy wykres, na którym:
#    - punkty ze zbioru A będą narysowane kolorem czerwonym,
#    - punkty ze zbioru B będą narysowane kolorem niebieskim.
# 11. Czy dwa wykresy są takie same?
# 12. Co się stanie jeżeli będziemy zwiększali odchylenie standardowe przy generacji punktów?
# 13. Albo przybliżymy do siebie punkty A i B?
# 14. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - argument `color='red'` w funkcji `plt.plot`
# endregion

# Twoje rozwiązanie
def result(point):
    return ...

# Run Doctests
run_doctests(verbose=True)