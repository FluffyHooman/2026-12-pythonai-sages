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
from typing import Callable
User: type
doctest: Callable[[str], None]

# endregion

# Treść zadania
# 1. Dla kodu z listingu
# 2. Napisz własną uproszczoną implementację `doctest`
# 3. Dla uproszczenia przyjmij, że zwracana zawsze będzie tylko jedna linia (bezpośrednio poniżej testu)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class User:
    """
    New User
    """

    def __init__(self, name):
        self.name = name

    def say_hello(self, lang='en'):
        """
        prints greeting according to the language

        >>> User(name='Alice').say_hello(lang='es')
        '¡hola Alice!'

        >>> User(name='Bob').say_hello(lang='pl')
        'Witaj Bob!'
        """
        if lang == 'en':
            return f'hello {self.name}'
        elif lang == 'es':
            return f'¡hola {self.name}!'
        elif lang == 'pl':
            return f'Witaj {self.name}!'
        else:
            return f'hello {self.name}!'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)