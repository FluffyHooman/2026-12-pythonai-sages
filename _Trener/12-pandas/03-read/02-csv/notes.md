---
url: https://python3.info/pandas/read/csv.html
---

# Read CSV
* File paths works also with URLs

```pycon



```

## Parameters
* `delimiter` - field separator
* `header` - row number(s) containing column labels and marking the start of the data
* `names` - how to name columns
* `index_col` - which column should be an index
* `usecols` - which columns to use
* `skiprows` - how many rows to skip, from the top
* `skipfooter` - how many rows to skip, from the bottom
* `nrows` - how many rows to read
* `skip_blank_lines` - skip blank lines?
* `parse_dates` - parse dates (convert to dates) values in those columns
* `chunksize` - how many rows to read at once (useful for working with data greater than available RAM)
* `thousands` - thousand separator (comma, period, space or `None`)
* `decimal` - decimal separator (comma or period)
* `encoding` - file encoding, default: `utf-8`

```pycon



```

## Parse Dates
* `DATA = 'https://python3.info/_static/example.csv'`
* `pd.read_csv(DATA, parse_dates=['lastlogin'])`

```pycon



```

## Header
* `DATA = 'https://python3.info/_static/example.csv'`

```pycon



```

## Rename Columns
* `DATA = 'https://python3.info/_static/example.csv'`

```pycon



```

## Use Columns
* `DATA = 'https://python3.info/_static/example.csv'`
* `pd.read_csv(DATA, usecols=['firstname', 'lastname', 'age'])`

```pycon



```

## Index Column
* `DATA = 'https://python3.info/_static/example.csv'`

```pycon



```

## Encoding
* `DATA = 'https://python3.info/_static/example.csv'`
* `utf-8` (default)
* `utf-16`
* `cp1250` or `windows-1250`
* `iso-8859-2`

```pycon



```

## Delimiter
* `DATA = 'https://python3.info/_static/example.csv'`
* `pd.read_csv(DATA, delimiter=',')`

```pycon



```

## Thousands
* `DATA = 'https://python3.info/_static/example.csv'`
* 100000000 - no separator
* 100,000,000 - English speaking countries
* 100.000.000 - non-English speaking countries
* 100 000 000 - international recommendation
* 100'000'000 - apostrophe separator
* 10,00,00,000 - Indian numbering system

```pycon



```

## Decimal
* `DATA = 'https://python3.info/_static/example.csv'`
* 1.00 - dot separator (English speaking countries)
* 1,00 - comma separator (non-English speaking countries)

```pycon



```

## Compressed
* `DATA = 'https://python3.info/_static/example.zip'`
* `pd.read_csv(DATA, compression='zip')`
* `pd.read_csv(DATA, compression='infer')`
* If the extension is `.gz`, `.bz2`, `.zip`, and `.xz`, the corresponding compression method is automatically selected

```pycon



```

