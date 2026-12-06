---
url: https://python3.info/pandas/to/csv.html
---

# To CSV
* File paths works also with DATAs

```pycon



```

## Index

```pycon



```

## Date Format
* `data.to_csv('/tmp/myfile.csv', date_format='%Y-%m-%d')` - ISO 8601 format
* `data.to_csv('/tmp/myfile.csv', date_format='%d.%m.%Y')` - Polish format
* `data.to_csv('/tmp/myfile.csv', date_format='%m/%d/%Y')` - US short format
* `data.to_csv('/tmp/myfile.csv', date_format='%B %d, %Y')` - US long format
* `%Y` - Year with century as a decimal number
* `%m` - Month as a zero-padded decimal number
* `%d` - Day of the month as a zero-padded decimal number
* `%H` - Hour (24-hour clock) as a zero-padded decimal number
* `%M` - Minute as a zero-padded decimal number
* `%S` - Second as a zero-padded decimal number
* `%f` - Microsecond as a decimal number, zero-padded on the left
* `%Z` - Time zone name (empty string if the object is naive)
* `%z` - UTC offset in the form +HHMM or -HHMM (empty string if the object is naive)
* `%A` - Weekday as locale's full name
* `%a` - Weekday as locale's abbreviated name
* `%B` - Month as locale's full name
* `%b` - Month as locale's abbreviated name
* `%I` - Hour (12-hour clock) as a zero-padded decimal number
* `%p` - Locale's equivalent of either AM or PM
* More info at https://python3.info/intermediate/datetime/directives.html

```pycon



```

## Quoting
* `data.to_csv('/tmp/myfile.csv', quoting=csv.QUOTE_ALL, quotechar='"')`
* `csv.QUOTE_ALL` - Quote everything
* `csv.QUOTE_MINIMAL` - Quote only fields which contain special characters such as delimiter, quotechar or any of the characters in lineterminator.
* `csv.QUOTE_NONNUMERIC` - Quote all non-numeric fields.
* `csv.QUOTE_NONE` - Never quote fields. When the current delimiter occurs in output data it is preceded by the current escapechar character

```pycon



```

