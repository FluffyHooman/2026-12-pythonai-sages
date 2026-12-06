---
url: https://python3.info/intermediate/string/encoding.html
---

# String Encoding
* ASCII
* ASCII Extended
* ISO-8859
* Windows Encoding
* Unicode Encoding

```pycon



```

## Problem
* `bin('a')`

```pycon



```

## Solution
* `bin(ord('a'))`
* ASCII value of character

```pycon



```

## ASCII
* ASCII - American Standard Code for Information Interchange
* 7-bit encoding
* From 0b0000000 to 0b1111111 (0 to 127)

```pycon



```

## ASCII Extended
* 8-bit encoding
* From 0b00000000 to 0b11111111 (0 to 255)

```pycon



```

## ISO-8859
* ISO - International Organization for Standardization
* ISO-8859 - character encoding standard
* ISO-8859-1 - Western European (Latin-1)
* ISO-8859-2 - Central European (Latin-2)
* ISO-8859-3 - South European (Latin-3)
* ISO-8859-4 - North European (Latin-4)
* ISO-8859-5 - Latin/Cyrillic
* ISO-8859-6 - Latin/Arabic
* ISO-8859-7 - Latin/Greek
* ISO-8859-8 - Latin/Hebrew
* ISO-8859-9 - Turkish (Latin-5)
* ISO-8859-10 - Nordic (Latin-6)
* ISO-8859-11 - Latin/Thai
* ISO-8859-12 - Latin/Devanagari (abandoned)
* ISO-8859-13 - Baltic Rim (Latin-7)
* ISO-8859-14 - Celtic (Latin-8)
* ISO-8859-15 - Latin-9 - A revision of 8859-1 with removed little-used symbols, replacing them with the euro sign € and the letters Š, š, Ž, ž, Œ, œ, and Ÿ)
* ISO-8859-16 - South-Eastern European (Latin-10) - Intended for Albanian, Croatian, Hungarian, Italian, Polish, Romanian and Slovene, but also Finnish, French, German and Irish Gaelic

```pycon



```

## Windows Encoding
* Windows is registered trademark of Microsoft
* `windows-1250` is called `cp1250`
* CP - Code Page
* cp42 - Windows Symbol
* cp874 - Windows Thai
* cp1250 - Windows Central Europe
* cp1251 - Windows Cyrillic
* cp1252 - Windows Western
* cp1253 - Windows Greek
* cp1254 - Windows Turkish
* cp1255 - Windows Hebrew
* cp1256 - Windows Arabic
* cp1257 - Windows Baltic
* cp1258 - Windows Vietnamese
* https://en.wikipedia.org/wiki/Windows_code_page

```pycon



```

## Unicode Encoding
* Unicode - character encoding standard
* UTF-8 - Unicode Transformation Format - ASCII compatible
* UTF-16 - Unicode Transformation Format - \uF600
* UTF-32 - Unicode Transformation Format - \U0001F600
* https://en.wikipedia.org/wiki/List_of_Unicode_characters
* https://symbl.cc/en/unicode-table/

```pycon



```

## UTF-32
* Fixed-length encoding
* 4 bytes per character
* Supports all Unicode characters

```pycon



```

## UTF-16
* Fixed-length encoding
* 2 bytes per character
* Supports all Unicode characters

```pycon



```

## UTF-8
* Variable-length encoding
* 1 to 4 bytes per character
* Supports all Unicode characters
* Most common encoding for web pages
* Compatible with ASCII

```pycon



```

## Default
* UTF-8

```pycon



```

