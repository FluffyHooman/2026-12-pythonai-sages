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

>>> import re
>>> from pathlib import Path
>>>
>>> comment = '^# My comment 1\\n# My comment 2\\n# My comment 3\\n$'
>>> content = Path(__file__).read_text()
>>> result = re.findall(comment, content, flags=re.MULTILINE)

>>> assert result != [], \
'Content is invalid; expected to have `# My comment 1` and `# My comment 2` and `# My comment 3`.'
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Dodaj komentarz wieloliniowy:
#    - pierwsza linia: My comment 1
#    - druga linia: My comment 2
#    - trzecia linia: My comment 3
# 2. Pamiętaj o dodaniu spacji po znaku `#`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Each line of a multiline comment should start with `# ` characters
# endregion

# Oczekiwany wynik
# >>> # My comment 1
# >>> # My comment 2
# >>> # My comment 3

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)