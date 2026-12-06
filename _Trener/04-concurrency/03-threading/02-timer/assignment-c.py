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

# Importy
import logging
import subprocess
from queue import Queue
from threading import Timer

# Treść zadania
# 1. Stwórz kolejkę `queue` do której dodasz różne polecenia systemowe do wykonania, np.:
#    - Linux/macOS: `['ls /tmp/', 'echo "test"', 'sleep 2']`,
#    - Windows: `['dir c:\\Windows', 'echo "test"', 'type %HOMEPATH%\\Desktop\\README.txt']`.
# 2. Następnie przygotuj trzy wątki workerów, które będą wykonywały polecenia z kolejki
# 3. Wątki powinny być uruchamiane jako `subprocess.run()` w systemie operacyjnym z timeoutem równym `TIMEOUT = 1.0` sekundy
# 4. Ilość poleceń może się zwiększać w miarę wykonywania zadania.
# 5. Wątki mają być uruchomione w tle (ang. `daemon`)
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Ustaw parametr `shell=True` dla `subprocess.run()`
# endregion

# Dane wejściowe
TIMEOUT = 1.0
DELAY = 1.0
COMMANDS = [
    'ls /home/myuser',
    'echo "test"',
    'sleep 2',
]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)