from datetime import datetime


SECOND = 1
MINUTE = 60 * SECOND
HOUR = 60 * MINUTE
DAY = 24 * HOUR
YEAR = 365.25 * DAY
MONTH = YEAR / 12


def timediff(a: datetime, b: datetime) -> dict[str,int]:
    diff = a - b
    date = diff.total_seconds()
    time = diff.seconds
    years, date = divmod(date, YEAR)
    months, date = divmod(date, MONTH)
    days, date = divmod(date, DAY)
    hours, time = divmod(time, HOUR)
    minutes, time = divmod(time, MINUTE)
    seconds, time = divmod(time, SECOND)
    return {
        'years': int(years),
        'months': int(months),
        'days': int(days),
        'hours': int(hours),
        'minutes': int(minutes),
        'seconds': int(seconds),
    }


if __name__ == '__main__':
    gagarin = datetime(1961, 4, 12, 6, 7)
    armstrong = datetime(1969, 7, 21, 2, 56, 15)
    result = timediff(armstrong, gagarin)
    print(result)
