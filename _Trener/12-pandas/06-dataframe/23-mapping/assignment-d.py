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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is pd.DataFrame, \
'Variable `result` has an invalid type; expected: `pd.DataFrame`.'

>>> pd.set_option('display.max_columns', 50)
>>> pd.set_option('display.max_rows', 200)
>>> pd.set_option('display.width', 500)
>>> pd.set_option('display.memory_usage', 'deep')
>>> pd.set_option('display.precision', 4)

>>> result  # doctest: +NORMALIZE_WHITESPACE
                                             Definicja                                             Sprzet                                     Oprogramowanie                                 Kryteria wyjsciowe
TRL
1    Zaobserwowanie i opisanie podstawowych zasad d...  Zebrano wiedze naukowa dotyczaca podstawowych ...  Zebrano wiedze naukowa dotyczaca podstawowych ...  Zweryfikowane publikacja badania lezacych u po...
2    Sformulowanie koncepcji technologicznej lub pr...  Stworzono innowacyjne rozwiazanie, zidentyfiko...  Zidentyfikowano praktyczne zastosowanie, ale m...  Udokumentowany opis aplikacji / koncepcji, kto...
3    Przeprowadzanie eksperymentalnie i analityczni...  Badania analityczne pozwalaja na umieszczenie ...  Opracowanie ograniczonej funkcjonalnosci do wa...  Udokumentowane wyniki analityczne / eksperymen...
4    Przeprowadzenie weryfikacji komponentow techno...  Stworzono niskiej wiernosci system lub jego ko...  Kluczowe, funkcjonalne komponenty oprogramowan...  Udokumentowane wyniki testow potwierdzajace zg...
5    Przeprowadzenie weryfikacji komponentow techno...  Stworzono sredniej wiernosci system lub jego k...  Zaimplementowane kompleksowe elementy oprogram...  Udokumentowane wyniki testow potwierdzajace zg...
6    Dokonanie demonstracji technologii w srodowisk...  Stworzono wysokiej wiernosci system lub jego k...  Stworzona prototypowa implementacja oprogramow...  Udokumentowane wyniki testow potwierdzajace zg...
7    Dokonanie demonstracji prototypu systemu w oto...  Stworzono wysokiej wiernosci system lub jego k...  Prototypowe oprogramowanie posiada wszystkie k...  Udokumentowane wyniki testow potwierdzajace zg...
8    Zakonczenie badan i demonstracja ostatecznej f...  Produkt koncowy w swojej ostatecznej konfigura...  Cale oprogramowanie zostalo gruntownie sprawdz...  Udokumentowane wyniki testow weryfikujacych pr...
9    Weryfikacja technologii w srodowisku operacyjn...  Produkt koncowy jest z powodzeniem obslugiwany...  Cale oprogramowanie zostalo gruntownie sprawdz...            Udokumentowane wyniki operacyjne misji.
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: pd.DataFrame

# endregion

# Importy
import pandas as pd

# Treść zadania
# 1. Wczytaj dane z `DATA` jako `df: pd.DataFrame`
# 2. Wybierz arkusz `Polish`
# 3. Ustaw nagłówek i index na dane zaczytane z pliku
# 4. Zwróć uwagę na encoding
# 5. Podmień polskie znaki diakrytyczne na litery z alfabetu angielskiego
# 6. Porównaj `df.replace(regex=True)` z `df.apply()`
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 'https://python3.info/_static/astro-trl.xlsx'

LETTERS_PLEN = {'ą': 'a', 'ć': 'c', 'ę': 'e',
                'ł': 'l', 'ń': 'n', 'ó': 'o',
                'ś': 's', 'ż': 'z', 'ź': 'z'}

# Oczekiwany wynik
# >>> result
#                                              Definicja                                             Sprzet                                     Oprogramowanie                                 Kryteria wyjsciowe
# TRL
# 1    Zaobserwowanie i opisanie podstawowych zasad d...  Zebrano wiedze naukowa dotyczaca podstawowych ...  Zebrano wiedze naukowa dotyczaca podstawowych ...  Zweryfikowane publikacja badania lezacych u po...
# 2    Sformulowanie koncepcji technologicznej lub pr...  Stworzono innowacyjne rozwiazanie, zidentyfiko...  Zidentyfikowano praktyczne zastosowanie, ale m...  Udokumentowany opis aplikacji / koncepcji, kto...
# 3    Przeprowadzanie eksperymentalnie i analityczni...  Badania analityczne pozwalaja na umieszczenie ...  Opracowanie ograniczonej funkcjonalnosci do wa...  Udokumentowane wyniki analityczne / eksperymen...
# 4    Przeprowadzenie weryfikacji komponentow techno...  Stworzono niskiej wiernosci system lub jego ko...  Kluczowe, funkcjonalne komponenty oprogramowan...  Udokumentowane wyniki testow potwierdzajace zg...
# 5    Przeprowadzenie weryfikacji komponentow techno...  Stworzono sredniej wiernosci system lub jego k...  Zaimplementowane kompleksowe elementy oprogram...  Udokumentowane wyniki testow potwierdzajace zg...
# 6    Dokonanie demonstracji technologii w srodowisk...  Stworzono wysokiej wiernosci system lub jego k...  Stworzona prototypowa implementacja oprogramow...  Udokumentowane wyniki testow potwierdzajace zg...
# 7    Dokonanie demonstracji prototypu systemu w oto...  Stworzono wysokiej wiernosci system lub jego k...  Prototypowe oprogramowanie posiada wszystkie k...  Udokumentowane wyniki testow potwierdzajace zg...
# 8    Zakonczenie badan i demonstracja ostatecznej f...  Produkt koncowy w swojej ostatecznej konfigura...  Cale oprogramowanie zostalo gruntownie sprawdz...  Udokumentowane wyniki testow weryfikujacych pr...
# 9    Weryfikacja technologii w srodowisku operacyjn...  Produkt koncowy jest z powodzeniem obslugiwany...  Cale oprogramowanie zostalo gruntownie sprawdz...            Udokumentowane wyniki operacyjne misji.

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)