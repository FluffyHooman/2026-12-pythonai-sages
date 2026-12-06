---
url: https://python3.info/intermediate/regex/literal-alternative.html
---

# Regex Literal Alternative
* Literals specifies what to find
* Alternative allows to search for two or more possible matches
* `|` - Alternative
* `a|b` - letter `a` or `b` (also works with expressions)

```pycon



```

## Lowercase Letters
* `string = 'Hello Alice'`
* `a|b` - lowercase letter `a` or `b`
* `a|b|c` - lowercase letter `a` or `b` or `c`
* `a|b|c|d|e` - lowercase letter `a` or `b` or `c` or `d` or `e`
* `a|b|c|d|e|f|g|h|i|j|k|l|m|n|o|p|q|r|s|t|u|v|w|x|y|z` - lowercase letters

```pycon



```

## Uppercase Letters
* `string = 'Hello Alice'`
* `A|B|C|D|E|F|G|H` - uppercase letter `A` or `B` or `C` or `D` or `E` or `F` or `G` or `H`
* `A|B|C|D|E|F|G|H|I|J|K|L|M|N|O|P|Q|R|S|T|U|V|W|X|Y|Z` - uppercase letters

```pycon



```

## Digits
* `string = 'Hello 1234'`
* `0|1|2` - digit `0` or `1` or `2`
* `0|1|2|3|4|5|6|7|8|9` - digits

```pycon



```

## Special Characters
* `string = 'Hello Alice!'`
* ` ` - space
* `,` - comma
* `!` - exclamation mark
* `\?` - question mark
* `\|` - vertical bar
* `,|;|!|@|#|%|&` - special characters

```pycon



```

## Mixed
* `string = 'Hello Alice'`
* `a|A|1` - lowercase letter `a`, uppercase letter `A`, digit `1`
* `a|b|c|A|B|C|1|2|3` - lowercase letters `a|b|c`, uppercase letters `A|B|C`, digits `1|2|3`

```pycon



```

