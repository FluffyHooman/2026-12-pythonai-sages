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

# Referencje
# [1] Authors: Wikipedia contributors
#     Title: Apollo 11
#     Publisher: Wikipedia
#     Year: 2019
#     Retrieved: 2019-12-14
#     URL: https://en.wikipedia.org/wiki/Apollo_11

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from pprint import pprint

>>> result = re.findall(result, DATA)
>>> pprint(result, compact=True, width=72)
['po', 'll', 'me', 'ri', 'ca', 'pa', 'ce', 'fl', 'ig', 'ha', 'ir', 'an',
 'de', 'um', 'an', 'oo', 'om', 'ma', 'nd', 'ei', 'rm', 'st', 'ro', 'un',
 'od', 'ul', 'il', 'uz', 'ld', 'ri', 'an', 'de', 'po', 'll', 'un', 'od',
 'ul', 'ag', 'ul', 'rm', 'st', 'ro', 'ec', 'am', 'ir', 'er', 'so', 'te',
 'nt', 'oo', 'ur', 'fa', 'ou', 'in', 'ut', 'at', 'ul', 'ld', 'ri', 'oi',
 'ne', 'in', 'ut', 'at', 'he', 'pe', 'ou', 'in', 'ut', 'xp', 'lo', 'ri',
 'it', 'he', 'am', 'ra', 'nq', 'ui', 'li', 'as', 'po', 'an', 'di', 'rm',
 'st', 'ro', 'ld', 'ri', 'ol', 'le', 'ct', 'ou', 'nd', 'un', 'at', 'er',
 'ia', 'ri', 'ac', 'ar', 'il', 'ic', 'ha', 'ol', 'li', 'le', 'om', 'ma',
 'od', 'ul', 'ol', 'um', 'bi', 'un', 'rb', 'er', 'oo', 'ur', 'fa', 'ou',
 'in', 'ut', 'ef', 'or', 'if', 'ti', 'ej', 'oi', 'ol', 'um', 'bi']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import re

# Treść zadania
# 1. Zdefiniuj `result: str` z wzorcem wyrażenia regularnego aby wyszukać
#    wszystkie dwu literowe pary wbudowane w słowach (będące częścią słowa, nie na początku ani na końcu)
#    przykład: ['po', 'll', 'me', 'ri', 'ca', 'pa', 'ce', ...]
# 2. Zdefiniuj tylko wzorzec regex (str), nie re.findall(...)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Use r-string
# endregion

# Dane wejściowe
DATA = """Apollo 11 was the American spaceflight that first landed
humans on the Moon. Commander (CDR) Neil Armstrong and lunar module
pilot (LMP) Buzz Aldrin landed the Apollo Lunar Module (LM) Eagle on
July 20th, 1969 at 20:17 UTC, and Armstrong became the first person
to step (EVA) onto the Moon's surface (EVA) 6 hours 39 minutes later,
on July 21st, 1969 at 02:56:15 UTC. Aldrin joined him 19 minutes later.
They spent 2 hours 31 minutes exploring the site they had named
Tranquility Base upon landing. Armstrong and Aldrin collected 47.5 pounds
(21.5 kg) of lunar material to bring back to Earth as pilot Michael Collins
(CMP) flew the Command Module (CM) Columbia in lunar orbit, and were on the
Moon's surface for 21 hours 36 minutes before lifting off to rejoin
Columbia."""

# Oczekiwany wynik
# >>> result
# ['po', 'll', 'me', 'ri', 'ca', 'pa', 'ce', 'fl', 'ig', 'ha', 'ir', 'an',
#  'de', 'um', 'an', 'oo', 'om', 'ma', 'nd', 'ei', 'rm', 'st', 'ro', 'un',
#  'od', 'ul', 'il', 'uz', 'ld', 'ri', 'an', 'de', 'po', 'll', 'un', 'od',
#  'ul', 'ag', 'ul', 'rm', 'st', 'ro', 'ec', 'am', 'ir', 'er', 'so', 'te',
#  'nt', 'oo', 'ur', 'fa', 'ou', 'in', 'ut', 'at', 'ul', 'ld', 'ri', 'oi',
#  'ne', 'in', 'ut', 'at', 'he', 'pe', 'ou', 'in', 'ut', 'xp', 'lo', 'ri',
#  'it', 'he', 'am', 'ra', 'nq', 'ui', 'li', 'as', 'po', 'an', 'di', 'rm',
#  'st', 'ro', 'ld', 'ri', 'ol', 'le', 'ct', 'ou', 'nd', 'un', 'at', 'er',
#  'ia', 'ri', 'ac', 'ar', 'il', 'ic', 'ha', 'ol', 'li', 'le', 'om', 'ma',
#  'od', 'ul', 'ol', 'um', 'bi', 'un', 'rb', 'er', 'oo', 'ur', 'fa', 'ou',
#  'in', 'ut', 'ef', 'or', 'if', 'ti', 'ej', 'oi', 'ol', 'um', 'bi']

# Twoje rozwiązanie
result = r''

# Run Doctests
run_doctests(verbose=True)