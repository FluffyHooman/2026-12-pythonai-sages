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
# [1] passwd(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/passwd/passwd.5.en.html

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> result = read(FILE)
>>> print(result)
# File: /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
alice:x:1000:1000:Alice:/home/alice:/bin/bash
bob:x:1001:1001:Bob:/home/bob:/bin/bash
carol:x:1002:1002:Carol:/home/carol:/bin/bash
dave:x:1003:1003:Dave:/home/dave:/bin/bash
eve:x:1004:1004:Eve:/home/eve:/bin/bash
mallory:x:1005:1005:Mallory:/home/mallory:/bin/bash
<BLANKLINE>

>>> from os import remove
>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
read: Callable[[str, str], str]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `read()` która zwraca zawartość pliku:
#    - parametr: `filepath: str`, `encoding: str`
#    - zwraca: `str` - treść pliku
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
FILE = '_temporary.txt'

with open(FILE, mode='wt', encoding='utf-8') as file:
    file.write("""# File: /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
alice:x:1000:1000:Alice:/home/alice:/bin/bash
bob:x:1001:1001:Bob:/home/bob:/bin/bash
carol:x:1002:1002:Carol:/home/carol:/bin/bash
dave:x:1003:1003:Dave:/home/dave:/bin/bash
eve:x:1004:1004:Eve:/home/eve:/bin/bash
mallory:x:1005:1005:Mallory:/home/mallory:/bin/bash
""")

# Oczekiwany wynik
# >>> read(DATA)
# """# File: /etc/passwd
# root:x:0:0:root:/root:/bin/bash
# daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
# bin:x:2:2:bin:/bin:/usr/sbin/nologin
# sys:x:3:3:sys:/dev:/usr/sbin/nologin
# alice:x:1000:1000:Alice:/home/alice:/bin/bash
# bob:x:1001:1001:Bob:/home/bob:/bin/bash
# carol:x:1002:1002:Carol:/home/carol:/bin/bash
# dave:x:1003:1003:Dave:/home/dave:/bin/bash
# eve:x:1004:1004:Eve:/home/eve:/bin/bash
# mallory:x:1005:1005:Mallory:/home/mallory:/bin/bash
# """
# <BLANKLINE>

# Twoje rozwiązanie
def read(filepath, encoding='utf-8'):
    return ...

# Run Doctests
run_doctests(verbose=True)