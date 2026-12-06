---
url: https://python3.info/intermediate/datetime/time.html
---

# Datetime Time
* `datetime.time()` - Time
* `time(hour, minute, second, microsecond)` - create time

```pycon



```

## Time Attributes
* `time.hour` - hour
* `time.minute` - minute
* `time.second` - second
* `time.microsecond` - microsecond

```pycon



```

## Errors
* Valid hour values are 0 to 23 (24 hour clock)
* Valid minute values are 0 to 59
* Valid second values are 0 to 59 (leap seconds are not supported)
* Valid microsecond values are 0 to 999999

```pycon



```

## Empty Arguments
* `def time(hour=0, minute=0, second=0, microsecond=0)` - create time
* `time()` - midnight

```pycon



```

