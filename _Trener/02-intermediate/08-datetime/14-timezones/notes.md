---
url: https://python3.info/intermediate/datetime/timezones.html
---

# Datetime Timezone
* Always keep dates and times only in UTC (**important!**)
* Datetimes should be converted to local time only when displaying to user
* Computerphile Time & Time Zones [#ytComputerphileTimeZones]_
* Abolition of Time Zones [#wikiAbolitionOfTimeZones]_
* Since Python 3.9: `PEP-615` -- Support for the IANA Time Zone Database in the Standard Library
* `python -m pip install tzdata`

```pycon



```

## How Many Timezones Are There?
* 24 standard time zones (UTC-1200 to UTC+1200)
* 38 time zones with 30 minutes offset (India UTC+0530, Australia UTC+0930)
* 8 time zones with 45 minutes offset (Nepal UTC+0545)
* Total 70 time zones
* Some countries has multiple time zones (USA 6, Russia 11)
* TZ database contains 598 time zones (341 zones + 257 links) [#wikiTzDatabase]_
* Some time zones has changed multiple times in history
* Some time zones has different Daylight Saving Time rules in history
* Some time zones has changed UTC offset multiple times in history
* * https://en.wikipedia.org/wiki/List_of_tz_database_time_zones#List_summaries

```pycon



```

## Daylight Saving Time
* Daylight Saving Time date is different for each country and even US state
* Australia is 9h 30m shifted
* India is UTC+0530 shifted
* Nepal is UTC+0545 shifted
* In southern hemisphere the Daylight Saving Time is opposite direction
* They subtract hour in March and add in October
* Samoa is on the international date line
* Samoa changed from UTC-1200 to UTC+1200 for easier trades with Australia
* During World War II England was GMT+0200
* Libya in 2013 discontinued DST with couple of days notice
* Israel is on a different timezone than Palestine (multiple timezones in one location, based on nationality)
* Change from Julian to Gregorian calendar caused to skip few weeks
* In 18th century World change from Julian to Gregorian calendar
* In 20th century Russia change from Julian to Gregorian calendar (different days which was skipped than for worldwide change)
* In britain until 16th century the year started on 25th of March
* Mind leap seconds (add, subtract)
* UTC includes leap seconds
* Astronomical time does not include leap seconds
* Google invented smear second (on the day of leap second) they add a small fraction of a second to each second that day until midnight
* Not all cities has DST https://www.timeanddate.com/time/us/arizona-no-dst.html

```pycon



```

## Timezone Naive Datetimes

```pycon



```

## Timezone Aware Datetimes

```pycon



```

## UTCNow
* `datetime.utcnow()` produces timezone naive datetimes!

```pycon



```

## IANA Time Zone Database
* https://en.wikipedia.org/wiki/List_of_tz_database_time_zones#List
* https://www.iana.org/time-zones
* https://pypi.org/project/tzdata/
* https://en.wikipedia.org/wiki/Time_in_Antarctica
* `python -m pip install tzdata`

```pycon



```

## ZoneInfo
* Since Python 3.9: `PEP-615` -- Support for the IANA Time Zone Database in the Standard Library
* https://docs.python.org/3/library/zoneinfo.html

```pycon



```

