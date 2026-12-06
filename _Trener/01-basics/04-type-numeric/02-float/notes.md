---
url: https://python3.info/basics/type-numeric/float.html
---

# Numeric Float
* Represents floating point number (vide IEEE-754)
* Could be both signed and unsigned
* Default `float` size is 64 bit
* Python automatically extends `float` when need bigger number

```pycon



```

## Unsigned
* Unsigned floating-point numbers are always non-negative

```pycon



```

## Signed
* Signed floating-point numbers can be positive or negative
* Positive floating-point numbers can be written with `+` sign, but it is optional

```pycon



```

## Without Zero Notation
* `.1` - notation without leading zero (0.1)
* `1.` - notation without trailing zero (1.0)
* Used by `numpy`

```pycon



```

## Engineering Notation
* The exponential is a number divisible by 3, i.e.: `1e3` (kilo), `1e-3` (milli)
* You can use both lower `e` or uppercase letter `E`
* Allows the numbers to explicitly match their corresponding SI prefixes
* Both negative and positive exponents are supported: `1e3`, `1e-3`
* Both negative and positive numbers are supported: `+1e3`, `-1e3`

```pycon



```

## Scientific notation
* A way of writing big or small numbers, i.e.: `1.23e3`, `1.23e-3`
* Both negative and positive numbers are supported: `+1.23e3`, `-1.23e3`
* Both negative and positive exponents are supported: `1.23e3`, `1.23e-3`
* Typical precision is 4 decimal places
* `1.23e3` is equal to `1230.0`
* `1.23e-3` is equal to `1.23e-3`

```pycon



```

## Conversion
* Builtin `float()` converts argument to `float`

```pycon



```

## Underscores
* Underscore (`_`) can be used as a thousand separator

```pycon



```

## Decimal Separator
* `1.0` - Decimal point - `float`
* `1,0` - Decimal comma - `tuple`
* `0٫‎1` - Arabic decimal separator (Left to right) is not supported
* More information: [#WikipediaDecimalSeparator]_

```pycon



```

## Round Function
* `round(number, ndigits)` - Round a number to `n` decimal places
* f-string rounding

```pycon



```

## Round Formatting
* `f'{number:.nf}'` - Round a number to `n` decimal places in string formatting

```pycon



```

## Further Reading
* Wikipedia. Decimal separator. Year: 2024. Retrieved: 2024-07-01. URL:  https://en.wikipedia.org/wiki/Decimal_separator

```pycon



```

## Recap
* Represents a floating-point number
* Could be signed or unsigned
* Default `float` size is 64 bit
* Underscore (`_`) can be used as a thousand separator
* Python automatically extends `float` when need bigger number
* Builtin function `float()` converts argument to `float`
* Builtin function `round(number, ndigits)` rounds a number to `n` decimal places
* f-string formatting can round a number to `n` decimal places in string formatting

```pycon



```

