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

>>> assert type(result) is str, 'result must be a str'

>>> assert not result.startswith('<p>'), 'result cannot start with <p>'

>>> assert not result.endswith('</p>'), 'result cannot end with </p>'

>>> from pprint import pprint
>>> pprint(result, width=72)
('We choose to go to the moon. We choose to go to the moon in this '
 'decade and do the other things, not because they are easy, but '
 'because they are hard, because that goal will serve to organize and '
 'measure the best of our energies and skills,because that challenge '
 'is one that we are willing to accept, one we are unwilling to '
 'postpone, and one which we intend to win, and the others, too.')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import re

# Treść zadania
# 1. Zdefiniuj `result: str` z tekstem paragrafu zaczynającego się od słów:
#        "We choose to go to the moon"
# 2. Użyj `re.finditer()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - All HTML paragraphs starts with `<p>` and ends with `</p>`
# - In real life paragraphs parsing is more complex
# - You can iterate over the results of `re.findall()`
# - `re.finditer()`
# - `str.startswith()`
# endregion

# Dane wejściowe
DATA = (
    "<h1>TEXT OF PRESIDENT JOHN KENNEDY'S RICE STADIUM MOON SPEECH</h1>\n"
    "<p>President Pitzer, Mr. Vice President, Governor, "
    "CongressmanThomas, Senator Wiley, and Congressman Miller, Mr. Webb, "
    "Mr.Bell, scientists, distinguished guests, and ladies and "
    "gentlemen:</p><p>We choose to go to the moon. We choose to go to "
    "the moon in this decade and do the other things, not because they "
    "are easy, but because they are hard, because that goal will serve "
    "to organize and measure the best of our energies and skills,because "
    "that challenge is one that we are willing to accept, one we are "
    "unwilling to postpone, and one which we intend to win, and the "
    "others, too.</p><p>It is for these reasons that I regard the "
    "decision last year to shift our efforts in space from low to high "
    "gear as among the most important decisions that will be made during "
    "my incumbency in the office of the Presidency.</p><p>In the last 24 "
    "hours we have seen facilities now being created for the greatest "
    "and most complex exploration in man's history.We have felt the "
    "ground shake and the air shattered by the testing of a Saturn C-1 "
    "booster rocket, many times as powerful as the Atlas which launched "
    "John Glenn, generating power equivalent to 10,000 automobiles with "
    "their accelerators on the floor.We have seen the site where the F-1 "
    "rocket engines, each one as powerful as all eight engines of the "
    "Saturn combined, will be clustered together to make the advanced "
    "Saturn missile, assembled in a new building to be built at Cape "
    "Canaveral as tall as a48 story structure, as wide as a city block, "
    "and as long as two lengths of this field.</p>"
)

PATTERN = r'<p>(.*?)</p>'

# Oczekiwany wynik
# >>> result
# ('We choose to go to the moon. We choose to go to the moon in this '
#  'decade and do the other things, not because they are easy, but '
#  'because they are hard, because that goal will serve to organize and '
#  'measure the best of our energies and skills,because that challenge '
#  'is one that we are willing to accept, one we are unwilling to '
#  'postpone, and one which we intend to win, and the others, too.')

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)