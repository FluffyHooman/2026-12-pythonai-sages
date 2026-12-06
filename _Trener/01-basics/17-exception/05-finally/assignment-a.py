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

>>> assert sys.version_info >= (3, 10), \
'Python has an is invalid version; expected: `3.10` or newer.'

>>> result = open(__file__).read()
>>> assert 'except'+':' not in result, \
'Do not leave empty except'

>>> convert(1)
done
True
>>> convert(1.0)
done
True
>>> convert(1,0)
Traceback (most recent call last):
TypeError: convert() takes 1 positional argument but 2 were given

>>> convert('1')
done
True
>>> convert('1.0')
done
True
>>> convert('1,0')
done
False

>>> convert((1.0))
done
True
>>> convert((1,0))
done
False

>>> convert([1])
done
False
>>> convert([1.0])
done
False
>>> convert([1,0])
done
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Any
convert: Callable[[Any], bool]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `convert`
# 2. Spróbuj przekonwertować (ale nie zwracaj) argument `value` do `float`
# 3. Jeżeli wystąpi jakikolwiek wyjątek, to zwróć `False`
# 4. Jeżeli nie wystąpi żaden wyjątek, to zwróć `True`
# 5. Po wszystkim (niezależnie czy wystąpił wyjątek czy nie), wypisz 'done'
# 6. Użyj `try`, `except`, `else`, `finally`
# 7. Nie pozostawiaj pustego `except`
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `try`
# - `except`
# - `else`
# - `finally`
# endregion

# Oczekiwany wynik
# >>> convert('1')
# done
# True
#
# >>> convert('1.0')
# done
# True
#
# >>> convert('1,0')
# done
# False
#
# >>> convert((1.0))
# done
# True
#
# >>> convert((1,0))
# done
# False

# Twoje rozwiązanie
def convert(value):
    try:
        float(value)
    except Exception:
        return False
    else:
        return True

# Run Doctests
run_doctests(verbose=True)