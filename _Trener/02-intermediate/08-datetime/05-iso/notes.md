---
url: https://python3.info/intermediate/datetime/iso.html
---

# Datetime ISO-8601
* ISO 8601 is an International Standard [#wikiISO8601]_

```pycon



```

## Dates
* Year-Month-Day
* Format: `YYYY-mm-dd`
* Example: 1969-07-21

```pycon



```

## Time
* 24 hour clock
* Format: `HH:MM:SS.ffffff` or `HH:MM:SS` or `HH:MM`
* Example: 12:34, 12:34:56, 12:34:56.123456
* Optional seconds and microseconds
* `00:00` - midnight, at the beginning of a day
* `23:59:59.999999` - midnight, at the end of a day

```pycon



```

## Date and Time
* Format: `YYYY-mm-ddTHH:MM:SS.ffffff`
* Example: 1969-07-21T02:56:15.123456
* "T" separates date and time)
* Optional seconds and microseconds

```pycon



```

## Timezone
* Format: YYYY-mm-ddTHH:MM:SS.ffffff+0000
* Format: YYYY-mm-ddTHH:MM:SS.ffffff+00:00
* Format: `YYYY-mm-ddTHH:MM:SS.ffffffUTC`
* Format: `YYYY-mm-ddTHH:MM:SS.ffffffZ`
* Example: 1969-07-21T02:56:15.123456Z
* Optional seconds and microseconds
* "Z" (Zulu) means UTC

```pycon



```

## Week
* Format: `YYYY-Www`
* The ISO 8601 definition for week 01 is the week with the first Thursday of the Gregorian year (i.e. of January) in it. [#wikisoweekdate]_
* `2000-W01` - 1st week of 2000
* `2000-W53` - 53th week of 2000

```pycon



```

## Weekday
* Format: `YYYY-Www-dd`
* Week starts on Monday
* ISO defines Monday as one
* Note year/month changes during the week
* `2000-W01-1` - Monday, January 3rd, 2000
* `2009-W53-7` - Sunday, December 31st, 2010

```pycon



```

## Duration
* Format: `P...Y...M...DT...H...M...S`
* Example: P8Y3M8DT20H49M15S
* `P` - period - placed at the start of the duration representation
* `Y` - number of years
* `M` - number of months
* `W` - number of weeks
* `D` - number of days
* `T` - precedes the time components of the representation
* `H` - number of hours
* `M` - number of minutes
* `S` - number of seconds

```pycon



```

## To ISO Format
* `datetime.isoformat()`
* `date.isoformat()`
* `time.isoformat()`

```pycon



```

## From ISO Format
* `datetime.fromisoformat()`
* `date.fromisoformat()`
* `time.fromisoformat()`

```pycon



```

