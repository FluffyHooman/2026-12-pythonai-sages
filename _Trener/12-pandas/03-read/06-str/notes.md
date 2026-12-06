---
url: https://python3.info/pandas/read/str.html
---

# Read String
* File paths works also with URLs
* `io.StringIO` Converts `str` to File-like object

```pycon



```

## Read From String
* `pd.read_csv()` with `io.StringIO`
* Read CSV file from string into DataFrame.

```pycon



```

## Read Table
* `pd.read_table()`
* `delimiter=r'\s*\|\s*'`
* `engine='python'`
* `skiprows=3`
* `usecols=[1, 2, 3]`
* `names=['firstname', 'lastname', 'age']`
* Read general delimited file into DataFrame.

```pycon



```

