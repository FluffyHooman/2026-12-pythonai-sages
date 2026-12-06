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
"""
from doctest import testmod as run_doctests

# endregion

# Importy
from unittest.mock import Mock

# Treść zadania
# 1. Napisz grę w zgadywanie liczby `HIDDEN_NUMBER` wygenerowanej przez komputer
# 2. Jeżeli gracz poda mniejszą liczbę, to wypisz `Too low! Try again.` i kontynuuj grę
# 3. Jeżeli gracz poda większą liczbę, to wypisz `Too high! Try again.` i kontynuuj grę
# 4. Jeżeli gracz zgadnie liczbę, to wypisz `Congratulations! You have guessed the number.` i zakończ grę
# 5. Gra toczy się aż do momentu gdy użytkownik zgadnie
# 6. Wymagania niefunkcjonalne:
#    - Użytkownik zawsze wpisze tylko jedną cyfrę
#    - Użytkownik nie wpisze żadnych nieprawidłowych znaków lub dłuższych liczb
#    - Skorzystaj z funkcji `input()` tak jak normalnie
#    - `Mock` zasymuluje wpisanie liczb przez użytkownika
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Stop` or `Ctrl+C` kills infinite loop
# - `<` - less than operator
# - `>` - greater than operator
# - `==` - equals operator
# - `while True`
# - `int()`
# - `input(prompt)`
# - `\n` - newline
# - `print()`
# endregion

# Dane wejściowe
HIDDEN_NUMBER = 4

input = Mock(side_effect=['0', '9', '1', '8', '2', '7', '3', '6', '4'])

# Oczekiwany wynik
# Too low! Try again.
# Too high! Try again.
# Too low! Try again.
# Too high! Try again.
# Too low! Try again.
# Too high! Try again.
# Too low! Try again.
# Too high! Try again.
# Congratulations! You have guessed the number.

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)