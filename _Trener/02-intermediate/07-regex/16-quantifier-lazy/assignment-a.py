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

>>> result = re.findall(result, DATA, flags=re.DOTALL)
>>> pprint(result, compact=True, width=80)
['Apollo 11 was the American spaceflight that first landed\\n'
 'humans on the Moon.',
 'Commander (CDR) Neil Armstrong and lunar module\\n'
 'pilot (LMP) Buzz Aldrin landed the Apollo Lunar Module (LM) Eagle on\\n'
 'July 20th, 1969 at 20:17 UTC, and Armstrong became the first person\\n'
 "to step (EVA) onto the Moon's surface (EVA) 6 hours 39 minutes later,\\n"
 'on July 21st, 1969 at 02:56:15 UTC.',
 'Aldrin joined him 19 minutes later.',
 'They spent 2 hours 31 minutes exploring the site they had named\\n'
 'Tranquility Base upon landing.',
 'Armstrong and Aldrin collected 47.',
 'Earth as pilot Michael Collins\\n'
 '(CMP) flew the Command Module (CM) Columbia in lunar orbit, and were on the\\n'
 "Moon's surface for 21 hours 36 minutes before lifting off to rejoin\\n"
 'Columbia.']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import re

# Treść zadania
# 1. Zdefiniuj `result: str` z wzorcem wyrażenia regularnego aby wyszukać
#    wszystkie zdania (zaczynają się dużą literą, później dowolne znaki do pierwszej kropki)
#    przykład: ['Apollo 11 was the American spaceflight that first landed humans on the Moon.', ...]
# 2. Zdefiniuj tylko wzorzec regex (str), nie re.findall(...)
# 3. Uruchom doctesty - wszystkie muszą się powieść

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
# ['Apollo 11 was the American spaceflight that first landed\\n'
#  'humans on the Moon.',
#  'Commander (CDR) Neil Armstrong and lunar module\\n'
#  'pilot (LMP) Buzz Aldrin landed the Apollo Lunar Module (LM) Eagle on\\n'
#  'July 20th, 1969 at 20:17 UTC, and Armstrong became the first person\\n'
#  "to step (EVA) onto the Moon's surface (EVA) 6 hours 39 minutes later,\\n"
#  'on July 21st, 1969 at 02:56:15 UTC.',
#  'Aldrin joined him 19 minutes later.',
#  'They spent 2 hours 31 minutes exploring the site they had named\\n'
#  'Tranquility Base upon landing.',
#  'Armstrong and Aldrin collected 47.',
#  'Earth as pilot Michael Collins\\n'
#  '(CMP) flew the Command Module (CM) Columbia in lunar orbit, and were on the\\n'
#  "Moon's surface for 21 hours 36 minutes before lifting off to rejoin\\n"
#  'Columbia.']

# Twoje rozwiązanie
result = r''

# Run Doctests
run_doctests(verbose=True)